# Website Uptime Checker

![Tests](https://github.com/damini-gidwani/Uptime-Checker/actions/workflows/test.yml/badge.svg)

![Website Monitor](https://github.com/damini-gidwani/Uptime-Checker/actions/workflows/monitor.yml/badge.svg)

A Python-based tool that checks the availability of multiple websites and reports their HTTP status codes and response times. The application can run locally, inside a Docker container, or through GitHub Actions for automated monitoring. It maintains a persistent history of website checks in a JSON file.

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
- Includes automated tests using pytest.
- Uses Ruff for Python linting.
- Runs automated CI checks through GitHub Actions on pushes and pull requests targeting `main`.
- Automatically monitors websites every 30 minutes using GitHub Actions.
- Supports manually triggering website monitoring through GitHub Actions.
- Automatically commits updated monitoring history to the repository.
- Returns appropriate exit codes:
  - `0` – All websites are UP.
  - `1` – One or more websites are DOWN, or an input error occurs.

## Project Structure

```text
Uptime-Checker/
├── .github/
│   └── workflows/
│       ├── test.yml
│       └── monitor.yml
├── results/
│   └── history.json
├── screenshots/
│   └── output.png
├── tests/
│   └── test_check.py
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
- Docker Desktop (for Docker usage)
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

## Automated Testing

The project uses pytest to test important application functionality.

Run tests locally:

```bash
python -m pytest -v
```

Tests cover:

- Invalid URL handling.
- Loading website URLs while skipping blank lines.
- Handling empty website list files.
- Appending results to JSON history.

## Code Quality with Ruff

Ruff is used to check Python code for linting issues.

Run:

```bash
ruff check .
```

## GitHub Actions

The project uses two GitHub Actions workflows.

### 1. Continuous Integration (CI)

Workflow file: `.github/workflows/test.yml`

The CI workflow automatically runs when code is pushed to the `main` branch or when a pull request targets `main`.

It performs the following steps:

1. Checks out the repository.
2. Sets up Python.
3. Installs project dependencies, pytest, and Ruff.
4. Runs Ruff linting.
5. Executes pytest tests.

This helps detect code quality issues and test failures automatically.

### 2. Scheduled Website Monitoring

Workflow file: `.github/workflows/monitor.yml`

The monitoring workflow automatically runs every 30 minutes using a GitHub Actions cron schedule.

It also supports manual execution through the `workflow_dispatch` trigger.

During each execution, it:

1. Checks out the repository.
2. Sets up Python and installs dependencies.
3. Executes the website uptime checker.
4. Saves the monitoring results to `results/history.json`.
5. Commits and pushes updated history to the repository when changes are detected.

The workflow is configured to continue to the history-saving step even when the checker reports a website as DOWN.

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

The history file is stored on the host using a Docker volume during local Docker execution. GitHub Actions also commits updated history to the repository after monitoring runs.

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
- pytest
- Ruff
- Docker
- GitHub Actions
- JSON
- Git and GitHub

## Output Screenshot

![Uptime Checker Output](screenshots/output.png)