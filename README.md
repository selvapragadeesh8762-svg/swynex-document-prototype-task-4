# SWYNEX Task 4 - Document Prototype

## Project
Simulated Sensor Monitor (fictional practice case). This is a software-only
prototype; no physical sensors or production systems were connected.

## Files
- `practice-data-original.csv` - unchanged working copy of supplied practice input.
- `sensor-monitor-output.csv` - output with threshold comparison fields.
- `sensor_monitor.py` - reproducible local processing script.
- `validation-results.csv` - completed supplied validation-template structure.
- `validation-results.txt` - readable test log and evidence notes.
- `empty-input-test.csv` - header-only empty-input test.
- `constraint-violation-test.csv` - clearly labeled synthetic invalid test record.
- `prototype-documentation.pdf` - main report.

## Tools and setup
- Python 3
- pandas
- CSV files
Run from this folder:
```bash
python sensor_monitor.py practice-data-original.csv sensor-monitor-output.csv
```
Install pandas if required:
```bash
python -m pip install pandas
```

## Input fields
`sample_id` is a synthetic identifier; `timestamp` is ISO date/time;
`sensor` is a fictional sensor category; `value` and `threshold` are
fictional practice values; `status` is the supplied record status.
The supplied dictionary does not specify physical units, so no units are assumed.

## Processing rule
A record is marked `ALERT - ABOVE THRESHOLD` when `value > threshold`.
Otherwise it is marked `NORMAL - WITHIN THRESHOLD`. Original fields are retained.
The supplied `status` field is preserved and is not overwritten by the monitor result.

## Virtual wiring / logical architecture
Fictional sensor sources (voltage, current, temperature) -> signal acquisition
/ ADC concept -> microcontroller concept -> threshold comparison logic ->
status indicator / display concept and CSV log.
This is a documentation-level logical flow only. Pin numbers, voltage levels,
sensor models and actual circuit connections are not specified by the supplied
materials and are therefore not claimed.

## Assumptions and constraints
- Input data is synthetic and contains 24 records with six fields.
- Values and thresholds are numeric and non-negative.
- Supported sensor labels: voltage, current, temperature.
- Supported status labels: open, pending, closed.
- `value > threshold` is the alert rule; equality is treated as within threshold.
- Units and calibration details are not supplied.
- No missing values are silently replaced; invalid/missing numeric fields are rejected.
- The prototype does not validate real sensor accuracy, electrical safety,
  timing, connectivity, hardware pin mapping or physical performance.

## Validation
See `validation-results.csv` and `validation-results.txt` for normal, empty-input,
and constraint-violation cases. Synthetic test records are labeled as such.
