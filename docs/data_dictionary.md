# Data dictionary

| Field | Type | Meaning | Unit |
|---|---|---|---|
| machine_id | string | Stable virtual machine identifier | — |
| timestamp | ISO 8601 string | Time of the sensor sample | local/naive in current demo |
| temperature_c | float | Simulated temperature | °C |
| vibration_mm_s | float | Simulated vibration magnitude | mm/s |
| pressure_bar | float | Simulated pressure | bar |
| rotational_speed_rpm | float | Simulated rotational speed | rpm |
| workload_pct | float | Simulated workload | percent |
| machine_age_hours | float | Accumulated machine age | hours |

All fields in the current simulator are synthetic. Temperature currently has no explicit upper validation bound; other numeric fields have broad sanity bounds in `src/data/validation.py`. These bounds are not operating specifications.
