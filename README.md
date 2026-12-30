# Website Uptime Checker

A simple Python-based tool that checks the availability of multiple websites and reports their HTTP status codes and response times.

## Features

- Reads website URLs from `sites.txt`.
- Uses a 5-second timeout to prevent requests from hanging indefinitely.
- Checks multiple websites automatically.
- Displays website status as UP or DOWN.
- Shows HTTP status codes.
- Measures response time in milliseconds.
- Handles connection errors and timeouts without stopping the entire script.
- Handles missing or empty input files.
- Returns appropriate exit codes:
  - `0` – All websites are UP.
  - `1` – One or more websites are DOWN, or an input error occurs.

## Project Structure

```text
Uptime-Checker/
├── screenshots/
│   └── output.png
├── check.py
├── sites.txt
├── requirements.txt
├── README.md
└── .gitignore
```

## Requirements

- Python 3
- pip
- Internet connection

## Installation

1. Clone the repository:

```bash
git clone https://github.com/damini-gidwani/Uptime-Checker.git
```

2. Navigate to the project directory:

```bash
cd Uptime-Checker
```

3. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Configuration

Add the website URLs you want to monitor to `sites.txt`, one URL per line.

Example:

```text
https://google.com
https://github.com
https://example.com
```

## Usage

Run the uptime checker:

```bash
python check.py
```

The script displays a formatted report containing:

- Website URL
- Availability status
- HTTP status code
- Response time

## Exit Codes

| Exit Code | Meaning |
|---|---|
| 0 | All websites are UP |
| 1 | One or more websites are DOWN or an input error occurred |

## Technologies Used

- Python
- Requests Library
- Git and GitHub


## JSON Output

The script also supports JSON output using the `--json` argument.

Run:

```bash
python check.py --json
```

## Output Screenshot

![Uptime Checker Output](screenshots/output.png)