import requests
import time
import sys
import argparse
import json


# Command-line arguments
parser = argparse.ArgumentParser(
    description="Check the availability of websites."
)

parser.add_argument(
    "--json",
    action="store_true",
    help="Display results in JSON format"
)

args = parser.parse_args()


# Read websites from sites.txt
try:
    with open("sites.txt", "r", encoding="utf-8") as file:
        sites = file.readlines()

except FileNotFoundError:
    print("Error: sites.txt file not found!", file=sys.stderr)
    sys.exit(1)


# Remove whitespace and empty lines
sites = [site.strip() for site in sites if site.strip()]


# Check if sites.txt is empty
if not sites:
    print("Error: No websites found in sites.txt!", file=sys.stderr)
    sys.exit(1)


# Store results
results = []


# Check each website
for url in sites:

    try:
        # Start measuring response time
        start_time = time.perf_counter()

        response = requests.get(url, timeout=5)

        # Stop measuring response time
        end_time = time.perf_counter()

        response_time = (end_time - start_time) * 1000

        # Determine website status
        if response.status_code < 400:
            status = "UP"
        else:
            status = "DOWN"

        # Store website details
        results.append({
            "website": url,
            "status": status,
            "code": response.status_code,
            "response_time_ms": round(response_time, 2)
        })

    except requests.exceptions.Timeout:
        results.append({
            "website": url,
            "status": "DOWN",
            "code": None,
            "response_time_ms": None,
            "error": "Request timed out"
        })

    except requests.exceptions.ConnectionError:
        results.append({
            "website": url,
            "status": "DOWN",
            "code": None,
            "response_time_ms": None,
            "error": "Connection failed"
        })

    except requests.exceptions.RequestException as error:
        results.append({
            "website": url,
            "status": "DOWN",
            "code": None,
            "response_time_ms": None,
            "error": str(error)
        })


# Calculate summary
total_sites = len(results)

up_sites = sum(
    1 for result in results if result["status"] == "UP"
)

down_sites = sum(
    1 for result in results if result["status"] == "DOWN"
)


# Display JSON output
if args.json:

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


# Return exit code
if down_sites > 0:
    sys.exit(1)
else:
    sys.exit(0)
