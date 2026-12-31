# IoT Energy Monitoring — Map Sensor Flow

## Objective
This project documents and locally simulates the sensor-to-storage-to-display path for the internship task **Map sensor flow**.

## Architecture
See [`architecture.png`](architecture.png).

**Proposed flow:** Energy sensor → edge controller / IoT gateway → validation → processing → storage (CSV/database) → dashboard.

The supplied files are practice data. This repository does not connect to physical sensors, a real gateway, a cloud account, or a production database. The local Python script demonstrates input validation and creation of a validated CSV output.

## Input files
- `practice-data.csv` — supplied practice input (160 records).
- `mock-input.json` — supplied JSON mock input with the same record structure.
- `validation-template.csv` — original supplied blank validation template.
- `validation-results.csv` — completed test outcomes from the executed validation cases.

Columns in the supplied CSV:
- `timestamp`: ISO-8601 timestamp (UTC, indicated by `Z`)
- `sensor_id`: sensor identifier
- `watts`: numeric power reading
- `voltage`: numeric voltage reading
- `status`: observed values are `open`, `pending`, and `closed`

## Tools
- Python 3
- Python standard library (`csv`, `datetime`, `argparse`)
- GitHub for version control and submission

## Setup and run
1. Install Python 3.9 or later.
2. Open a terminal in the repository folder.
3. Run:

```bash
python src/validate_sensor_data.py practice-data.csv --output validated-data.csv
```

The script creates:
- `validated-data.csv` — accepted records
- `validation-errors.csv` — rejected records and reasons

## Validation rules
- All five columns must be present and non-empty.
- Timestamp must parse as ISO-8601.
- `watts` must be numeric and greater than or equal to zero.
- `voltage` must be numeric and greater than zero.
- `status` must be one of the values observed in the supplied dataset: `open`, `pending`, or `closed`.

These are documented project validation assumptions, not claims about physical sensor operating limits.

## Validation evidence
See [`validation-results.csv`](validation-results.csv) and the text logs in [`evidence/`](evidence/).
Three cases were executed:
1. Normal supplied input.
2. Missing required field.
3. Constraint violations (negative watts, zero voltage, unsupported status).

Do not interpret the simulated validation as proof of hardware, network, cloud, or dashboard operation.

## Assumptions and limitations
- The dataset is fictional practice data, not real customer or site telemetry.
- `watts` and `voltage` are treated as supplied numeric measurements; no electrical energy (kWh) is calculated because the brief does not define a sampling/integration method.
- The status field is retained as supplied; its operational meaning is not defined in the input.
- Storage is represented by local CSV output. A database can replace it in a deployed implementation.
- The edge controller, network transport, and dashboard are architecture components only; no hardware or live UI is included.
- No credentials, API keys, or personal records are used.

## Original-to-output workflow
`practice-data.csv` → `src/validate_sensor_data.py` → `validated-data.csv` + `validation-errors.csv` → validation evidence.

## Repository contents
```text
.
├── architecture.png
├── practice-data.csv
├── mock-input.json
├── validation-template.csv
├── validation-results.csv
├── validated-data.csv
├── validation-errors.csv
├── README.md
├── src/
│   └── validate_sensor_data.py
├── tests/
└── evidence/
    ├── pipeline-run.txt
    └── validation-results.txt
```
