# Server Report

## Project Overview

Server Report is a beginner Python project that analyzes a server inventory stored in a JSON file.

The program checks server status, identifies servers without owner tags, detects servers with high CPU usage (80% or above), and generates a CSV report containing the flagged servers.

## Features

- Loads server information from `servers.json`.
- Counts running and stopped servers.
- Identifies servers with missing owner tags.
- Detects servers with CPU usage of 80% or higher.
- Generates `report.csv` automatically.
- Handles missing input files gracefully.

## Technologies Used

- Python 3.10+
- JSON
- CSV
- VS Code

## Project Structure

```text
server-report/
├── servers.json
├── inventory.py
├── report.csv
└── README.md
```

## How to Run

1. Install Python 3.10 or newer.
2. Clone or download this repository.
3. Open the project folder in VS Code.
4. Run the following command:

```bash
python inventory.py
```

## Expected Output

```text
Servers: 7
Running: 5
Stopped: 2
Missing owner tag: web-03, cache-01
High CPU (80%+): web-01, cache-01
Report saved to report.csv
```

## Author

Favour R Andesati