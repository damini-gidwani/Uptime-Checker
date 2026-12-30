import requests
import time
import sys

# Read websites from sites.txt
try:
    with open("sites.txt", "r") as file:
        sites = file.readlines()

except FileNotFoundError:
    print("Error: sites.txt file not found!")
    sys.exit(1)


# Remove whitespace and empty lines
sites = [site.strip() for site in sites if site.strip()]


# Check if sites.txt is empty
if not sites:
    print("Error: No websites found in sites.txt!")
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
        results.append([
            url,
            status,
            response.status_code,
            f"{response_time:.2f} ms"
        ])

    except requests.exceptions.Timeout:
        results.append([url, "DOWN", "N/A", "N/A"])
        print(f"Warning: {url} timed out!")

    except requests.exceptions.ConnectionError:
        results.append([url, "DOWN", "N/A", "N/A"])
        print(f"Warning: Could not connect to {url}")

    except requests.exceptions.RequestException as error:
        results.append([url, "DOWN", "N/A", "N/A"])
        print(f"Warning: Request failed for {url}: {error}")


# Display results in a formatted table
print("\n" + "-" * 80)

print(
    f"{'WEBSITE':<35} "
    f"{'STATUS':<10} "
    f"{'CODE':<10} "
    f"{'RESPONSE TIME':<15}"
)

print("-" * 80)

for result in results:
    print(
        f"{result[0]:<35} "
        f"{result[1]:<10} "
        f"{result[2]:<10} "
        f"{result[3]:<15}"
    )

print("-" * 80)


# Display summary
total_sites = len(results)
up_sites = sum(1 for result in results if result[1] == "UP")
down_sites = sum(1 for result in results if result[1] == "DOWN")

print(f"Total websites checked : {total_sites}")
print(f"Websites UP            : {up_sites}")
print(f"Websites DOWN          : {down_sites}")


# Return exit code
if down_sites > 0:
    sys.exit(1)
else:
    sys.exit(0)
