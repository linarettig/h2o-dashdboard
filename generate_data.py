#!/usr/bin/env python3
"""Generate water_data.csv with 7 days of hourly data for two locations."""

import csv
from datetime import datetime, timedelta
import random
import math


def main():
    random.seed(42)
    start = datetime(2025, 2, 1, 0, 0, 0)
    locations = ["Upstream_River", "Downstream_Plant"]
    rows = []

    for location in locations:
        for hour_offset in range(168):  # 7 days * 24 hours
            dt = start + timedelta(hours=hour_offset)
            hour_of_day = dt.hour + dt.minute / 60

            # Temp: sinusoidal day/night, 10–25 °C (peak ~2 pm, minimum ~4 am)
            temp_c = 17.5 + 7.5 * math.sin(2 * math.pi * (hour_of_day - 14) / 24 + math.pi / 2)
            temp_c += random.gauss(0, 0.5)
            temp_c = max(10, min(25, temp_c))

            # DO: inverse to temperature, 6–10 mg/L
            do_mgl = 10 - (temp_c - 10) * (4 / 15)
            do_mgl += random.gauss(0, 0.15)
            do_mgl = max(6, min(10, round(do_mgl, 2)))

            # Turbidity: mostly 0–5, occasional spike up to 50
            if random.random() < 0.03:
                turbidity_ntu = round(random.uniform(25, 50), 2)
            else:
                turbidity_ntu = round(random.uniform(0, 5), 2)

            # pH: normal around 7.2
            ph = round(random.gauss(7.2, 0.35), 2)
            ph = max(6.0, min(8.5, ph))

            # Flow: random 45–55 cfs
            flow_cfs = round(random.uniform(45, 55), 2)

            rows.append({
                "DateTime": dt.strftime("%Y-%m-%d %H:%M:%S"),
                "Location": location,
                "pH": ph,
                "Temp_C": round(temp_c, 2),
                "Turbidity_NTU": turbidity_ntu,
                "DO_mgL": do_mgl,
                "Flow_cfs": flow_cfs,
            })

    # Sort by DateTime then Location for readable CSV
    rows.sort(key=lambda r: (r["DateTime"], r["Location"]))

    out_path = "water_data.csv"
    fieldnames = ["DateTime", "Location", "pH", "Temp_C", "Turbidity_NTU", "DO_mgL", "Flow_cfs"]
    with open(out_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} rows to {out_path}")


if __name__ == "__main__":
    main()
