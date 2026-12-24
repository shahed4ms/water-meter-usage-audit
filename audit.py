"""Calculate daily water use from cumulative meter readings."""

import argparse
import csv
from datetime import date, timedelta
from pathlib import Path


def report(path: Path, limit: int) -> list[str]:
    output = []
    previous = None
    with path.open(encoding="utf-8", newline="") as source:
        rows = csv.reader(source, strict=True)
        if next(rows, None) != ["date", "litres"]:
            raise ValueError("expected CSV header date,litres")
        for number, row in enumerate(rows, 2):
            try:
                day_text, total_text = row
                day = date.fromisoformat(day_text)
                total = int(total_text)
                if day.isoformat() != day_text or total < 0:
                    raise ValueError
            except ValueError:
                raise ValueError(f"row {number}: expected ISO date and nonnegative litres") from None
            if previous is not None:
                last_day, last_total = previous
                if day - last_day != timedelta(days=1):
                    raise ValueError(f"row {number}: readings must cover consecutive days")
                used = total - last_total
                if used < 0:
                    raise ValueError(f"row {number}: meter reading decreased")
                status = "high" if used > limit else "ok"
                output.append(f"{day},{used},{status}")
            previous = day, total
    if not output:
        raise ValueError("at least two readings are required")
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("readings", type=Path)
    parser.add_argument("--limit", type=int, required=True, help="daily threshold in litres")
    args = parser.parse_args()
    if args.limit < 0:
        parser.error("limit must be nonnegative")
    try:
        rows = report(args.readings, args.limit)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    print("date,litres_used,status")
    print("\n".join(rows))


if __name__ == "__main__":
    main()
