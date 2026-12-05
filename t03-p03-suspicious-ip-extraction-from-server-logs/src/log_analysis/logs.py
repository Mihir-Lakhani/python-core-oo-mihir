"""3.3 - Suspicious IP Extraction from Server Logs - Intermediate

Industry scenario:
    A security analyst wants the unique IP addresses that produced server
    errors (status 500 and above), and how many errors each caused.

Task:
    Parse log lines, then use a set comprehension for unique IPs and a
    dict comprehension for error counts.

Sample input:
    ['10.0.0.1 GET /home 200', '10.0.0.2 POST /pay 500',
     '10.0.0.3 GET /cart 502', '10.0.0.2 GET /pay 503']

Sample output:
    ips = ['10.0.0.2', '10.0.0.3']  # sorted for display
    counts = {'10.0.0.2': 2, '10.0.0.3': 1}

Industry skill learned:
    Log analysis fundamentals using set and dict comprehensions.
"""

from collections import Counter
from ipaddress import ip_address


def analyze_logs(lines: list[str]) -> tuple[list[str], dict[str, int]]:
    """Return sorted server-error IPs and their error counts."""
    records: list[tuple[str, int]] = []
    for line in lines:
        parts = line.split()
        if len(parts) != 4:
            raise ValueError("Each log must contain IP, method, path, and status")
        address, _method, _path, status_text = parts
        ip_address(address)
        status = int(status_text)
        if not 100 <= status <= 599:
            raise ValueError("HTTP status must be between 100 and 599")
        records.append((address, status))

    ips = {address for address, status in records if status >= 500}
    totals = Counter(address for address, status in records if status >= 500)
    counts = {address: totals[address] for address in sorted(ips)}
    return sorted(ips), counts


def main() -> None:
    """Read log lines and print the suspicious IP summary."""
    try:
        count = int(input("Number of log lines: "))
        if count < 0:
            raise ValueError("Number of log lines cannot be negative")
        lines = [input(f"Log {i + 1} (IP METHOD PATH STATUS): ") for i in range(count)]
        ips, counts = analyze_logs(lines)
        print("ips =", ips)
        print("counts =", counts)
    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
