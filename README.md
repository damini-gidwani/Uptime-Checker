# Website Uptime Checker

A Python-based tool that checks the availability of multiple websites and reports their HTTP status codes and response times. The application can run locally or inside a Docker container and maintains a persistent history of website checks in a JSON file.

## Features

- Reads website URLs from `sites.txt`.
- Uses a configurable timeout to prevent requests from hanging indefinitely.
- Checks multiple websites automatically.
- Displays website status as UP or DOWN.
- Shows HTTP status codes.
- Measures response time in milliseconds.
- Handles connection errors and timeouts without stopping the entire script.
- Handles missing or empty input files.
- Saves each run's results to a persistent JSON history file.
- Appends new results without overwriting previous history.
- Handles missing or corrupted history files without crashing.
- Supports environment variables for timeout and file paths.
- Supports Docker containerization.
- Uses Docker volumes to persist result history outside the container.
- Allows configuration changes without rebuilding the Docker image.
- Returns appropriate exit codes:
  - `0` – All websites are UP.
  - `1` – One or more websites are DOWN, or an input error occurs.

## Project Structure

```text
Uptime-Checker/
├── results/
│   └── history.json
├── screenshots/
│   └── output.png
├── .dockerignore
├── .env
├── .gitignore
├── Dockerfile
├── check.py
├── sites.txt
├── requirements.txt
└── README.md
```

**Note:** `.env` contains local configuration and is excluded from Git and the Docker build context.

## Requirements

- Python 3
- pip
- Docker Desktop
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

### Environment Variables

Create a `.env` file in the project directory to configure the application.

```env
TIMEOUT=5
SITES_FILE=sites.txt
HISTORY_FILE=results/history.json
```

| Variable | Description | Default |
|---|---|---|
| `TIMEOUT` | Request timeout in seconds | `5` |
| `SITES_FILE` | Path to website list | `sites.txt` |
| `HISTORY_FILE` | Path to JSON history file | `results/history.json` |

## Usage

Run the uptime checker locally:

```bash
python check.py
```

The script displays a formatted report containing:

- Website URL
- Availability status
- HTTP status code
- Response time

## JSON Output

The script also supports JSON output using the `--json` argument.

Run:

```bash
python check.py --json
```

## Docker Usage

### 1. Build the Docker Image

```bash
docker build -t uptimewatch .
```

### 2. Run the Container

**Linux / WSL / macOS (Bash):**

```bash
docker run --rm --env-file .env -v "$PWD/results:/app/results" uptimewatch
```

**Windows PowerShell:**

```powershell
docker run --rm --env-file .env -v "${PWD}/results:/app/results" uptimewatch
```

The results directory is mounted as a Docker volume, allowing history to persist even after the container stops or is removed.

### 3. Override Environment Variables

Change the timeout without rebuilding the Docker image.

**Linux / WSL / macOS:**

```bash
docker run --rm --env-file .env -e TIMEOUT=2 -v "$PWD/results:/app/results" uptimewatch
```

**Windows PowerShell:**

```powershell
docker run --rm --env-file .env -e TIMEOUT=2 -v "${PWD}/results:/app/results" uptimewatch
```

### 4. Mount a Custom Website List (Optional)

**Linux / WSL / macOS:**

```bash
docker run --rm --env-file .env -v "$PWD/results:/app/results" -v "$PWD/sites.txt:/app/sites.txt:ro" uptimewatch
```

**Windows PowerShell:**

```powershell
docker run --rm --env-file .env -v "${PWD}/results:/app/results" -v "${PWD}/sites.txt:/app/sites.txt:ro" uptimewatch
```

This allows the container to read the website list directly from the host machine.

## JSON History

Every execution appends the website check results to `results/history.json`.

Each history entry contains:

- Timestamp
- Website URL
- Availability status
- HTTP status code
- Response time in milliseconds

Example:

```json
{
    "timestamp": "2026-12-31T16:51:17+05:30",
    "website": "https://google.com",
    "status": "UP",
    "code": 200,
    "response_time_ms": 824.48
}
```

The history file is stored on the host using a Docker volume, so previous results remain available across multiple container runs.

Missing or corrupted history files are handled gracefully.

## Exit Codes

| Exit Code | Meaning |
|---|---|
| 0 | All websites are UP |
| 1 | One or more websites are DOWN or an input error occurred |

## Technologies Used

- Python
- Requests Library
- Python-dotenv
- Docker
- JSON
- Git and GitHub

## Output Screenshot

![Uptime Checker Output](screenshots/output.png)