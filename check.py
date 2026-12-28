import requests
import time
import sys
from pathlib import Path


def check_website(url):
    """
    Check website availability and response time.
    """

    try:
        start_time = time.perf_counter()

        response = requests.get(url, timeout=5)

        end_time = time.perf_counter()

        response_time = round(
            (end_time - start_time) * 1000, 2
        )

        status_code = response.status_code

        if status_code < 400:
            status = "UP"
        else:
            status = "DOWN"

        return status, status_code, response_time

    except requests.exceptions.RequestException:
        return "DOWN", "ERROR", "N/A"


def main():

    sites_file = Path(__file__).resolve().parent / "sites.txt"

    if not sites_file.exists():
        print("ERROR: sites.txt file not found.")
        return 1

    with sites_file.open("r", encoding="utf-8") as file:
        websites = [
            line.strip()
            for line in file
            if line.strip() and not line.lstrip().startswith("#")
        ]

    if not websites:
        print("ERROR: No websites found in sites.txt.")
        return 1

    print("=" * 85)
    print("UPTIMEWATCH - WEBSITE UPTIME MONITOR")
    print("=" * 85)

    print(
        f"{'Website':<45}"
        f"{'Status':<10}"
        f"{'HTTP Code':<12}"
        f"{'Time (ms)':<12}"
    )

    print("-" * 85)

    up_count = 0
    down_count = 0

    for website in websites:

        status, status_code, response_time = check_website(
            website
        )

        print(
            f"{website:<45}"
            f"{status:<10}"
            f"{str(status_code):<12}"
            f"{str(response_time):<12}"
        )

        if status == "UP":
            up_count += 1
        else:
            down_count += 1

    print("-" * 85)

    print(f"Total Websites : {len(websites)}")
    print(f"UP             : {up_count}")
    print(f"DOWN           : {down_count}")

    print("=" * 85)

    if down_count > 0:
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())