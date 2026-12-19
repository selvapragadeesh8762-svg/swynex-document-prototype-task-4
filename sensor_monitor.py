"""
SWYNEX Task 4 - Simulated Sensor Monitor
Run: python sensor_monitor.py practice-data-original.csv sensor-monitor-output.csv
Only uses local CSV files and synthetic practice data.
"""
import sys
import pandas as pd

REQUIRED = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
ALLOWED_SENSORS = {"voltage", "current", "temperature"}
ALLOWED_STATUS = {"open", "pending", "closed"}

def process(input_file, output_file):
    data = pd.read_csv(input_file)
    missing = [c for c in REQUIRED if c not in data.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    if data.empty:
        result = data[REQUIRED].copy()
        result["threshold_exceeded"] = pd.Series(dtype=bool)
        result["monitor_result"] = pd.Series(dtype=str)
        result.to_csv(output_file, index=False)
        print("0 records processed (empty input).")
        return result

    for col in ["value", "threshold"]:
        data[col] = pd.to_numeric(data[col], errors="coerce")
        if data[col].isna().any():
            raise ValueError(f"{col} contains missing or non-numeric values.")
        if (data[col] < 0).any():
            raise ValueError(f"{col} must be >= 0.")

    bad_sensors = set(data["sensor"].dropna()) - ALLOWED_SENSORS
    if bad_sensors:
        raise ValueError(f"Unsupported sensor type(s): {sorted(bad_sensors)}")
    bad_status = set(data["status"].dropna()) - ALLOWED_STATUS
    if bad_status:
        raise ValueError(f"Unsupported status value(s): {sorted(bad_status)}")
    if data[["sample_id", "timestamp", "sensor", "status"]].isna().any().any():
        raise ValueError("Required text field is missing.")

    data["threshold_exceeded"] = data["value"] > data["threshold"]
    data["monitor_result"] = data["threshold_exceeded"].map({
        True: "ALERT - ABOVE THRESHOLD",
        False: "NORMAL - WITHIN THRESHOLD"
    })
    data.to_csv(output_file, index=False)
    print(f"{len(data)} records processed; "
          f"{int(data['threshold_exceeded'].sum())} alerts; "
          f"{int((~data['threshold_exceeded']).sum())} normal.")
    return data

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python sensor_monitor.py input.csv output.csv")
        raise SystemExit(2)
    process(sys.argv[1], sys.argv[2])
