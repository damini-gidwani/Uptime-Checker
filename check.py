import argparse
import json
import os
import sys
import time
from datetime import datetime
from zoneinfo import ZoneInfo

import requests
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Environment variables with default values
TIMEOUT = int(os.getenv("TIMEOUT", "5"))
SITES_FILE = os.getenv("SITES_FILE", "sites.txt")
HISTORY_FILE = os.getenv("HISTORY_FILE", "results/history.json")


# Check one website
def check_site(url):

    try:
        start_time = time.perf_counter()

        response = requests.get(url, timeout=TIMEOUT)

        end_time = time.perf_counter()

        response_time = (end_time - start_time) * 1000

        if response.status_code < 400:
            status = "UP"
        else:
            status = "DOWN"

        return {
            "website": url,
            "status": status,
            "code": response.status_code,
            "response_time_ms": round(response_time, 2)
        }

    except requests.exceptions.Timeout:
        return {
            "website": url,
            "status": "DOWN",
            "code": None,
            "response_time_ms": None,
            "error": "Request timed out"
        }

    except requests.exceptions.ConnectionError:
        return {
            "website": url,
            "status": "DOWN",
            "code": None,
            "response_time_ms": None,
            "error": "Connection failed"
        }

    except requests.exceptions.RequestException as error:
        return {
            "website": url,
            "status": "DOWN",
            "code": None,
            "response_time_ms": None,
            "error": str(error)
        }


# Read websites from the configured file
def load_sites():

    try:
        with open(SITES_FILE, "r", encoding="utf-8") as file:
            sites = file.readlines()

    except FileNotFoundError:
        raise FileNotFoundError(f"{SITES_FILE} file not found!")

    sites = [site.strip() for site in sites if site.strip()]

    if not sites:
        raise ValueError(f"No websites found in {SITES_FILE}!")

    return sites


# Save results to history file
def save_history(results):

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            history = json.load(file)

            if not isinstance(history, list):
                history = []

    except (FileNotFoundError, json.JSONDecodeError):
        history = []

    timestamp = datetime.now(
        ZoneInfo("Asia/Kolkata")
    ).isoformat(timespec="seconds")

    for result in results:
        entry = {
            "timestamp": timestamp,
            **result
        }

        history.append(entry)

    # Create parent directory if it doesn't exist
    os.makedirs(os.path.dirname(HISTORY_FILE) or ".", exist_ok=True)

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)


# Display website results
def display_results(results, json_output=False):

    total_sites = len(results)

    up_sites = sum(
        1 for result in results if result["status"] == "UP"
    )

    down_sites = sum(
        1 for result in results if result["status"] == "DOWN"
    )

    # Display JSON output
    if json_output:

        output = {
            "results": results,
            "summary": {
                "total": total_sites,
                "up": up_sites,
                "down": down_sites
            }
        }

        print(json.dumps(output, indent=4))

    # Display table output
    else:

        print("\n" + "-" * 80)

        print(
            f"{'WEBSITE':<35} "
            f"{'STATUS':<10} "
            f"{'CODE':<10} "
            f"{'RESPONSE TIME':<15}"
        )

        print("-" * 80)

        for result in results:

            response_time = (
                f"{result['response_time_ms']:.2f} ms"
                if result["response_time_ms"] is not None
                else "N/A"
            )

            code = (
                result["code"]
                if result["code"] is not None
                else "N/A"
            )

            print(
                f"{result['website']:<35} "
                f"{result['status']:<10} "
                f"{code!s:<10} "
                f"{response_time:<15}"
            )

            if "error" in result:
                print(f"Warning: {result['website']}: {result['error']}")

        print("-" * 80)

        print(f"Total websites checked : {total_sites}")
        print(f"Websites UP            : {up_sites}")
        print(f"Websites DOWN          : {down_sites}")


# Main application function
def main():

    parser = argparse.ArgumentParser(
        description="Check the availability of websites."
    )

    parser.add_argument(
        "--json",
        action="store_true",
        help="Display results in JSON format"
    )

    args = parser.parse_args()

    # Load websites
    try:
        sites = load_sites()

    except (FileNotFoundError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    # Check all websites
    results = []

    for url in sites:
        result = check_site(url)
        results.append(result)

    # Display results
    display_results(results, json_output=args.json)

    # Save results to history
    save_history(results)

    # Return exit code
    down_sites = sum(
        1 for result in results if result["status"] == "DOWN"
    )

    if down_sites > 0:
        return 1

    return 0


# Execute only when the script is run directly
if __name__ == "__main__":
    sys.exit(main())
