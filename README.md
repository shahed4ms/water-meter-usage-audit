# Water Meter Usage Audit

Facilities staff can turn cumulative meter readings into daily consumption figures and flag days that exceed a chosen threshold.

## Skills demonstrated

Python CLI design and CSV validation. The tool checks chronological continuity and computes consumption from the difference between consecutive readings. It attributes usage to the date of the later reading.

## Setup and example

Use Python 3.10 or newer. No packages are required. The included demo uses synthetic readings from a single meter.

```csv
date,litres
2026-12-01,1000
2026-12-02,1120
2026-12-03,1380
2026-12-04,1580
```

Run from the repository directory.

```sh
python3 audit.py demo.csv --limit 200
python3 -m unittest -v
```

The audit prints:

```csv
date,litres_used,status
2026-12-02,120,ok
2026-12-03,260,high
2026-12-04,200,ok
```

## Limitations

Supply one cumulative reading per day, taken at the same time. The audit rejects meter resets, rollovers, and missing days. The threshold flags high usage for review and cannot determine its cause.

## Resume bullet

Built a dependency-free Python CLI that validates daily meter readings and flags high consumption. Tested threshold boundaries and verified that a decreasing reading aborts the report before output.
