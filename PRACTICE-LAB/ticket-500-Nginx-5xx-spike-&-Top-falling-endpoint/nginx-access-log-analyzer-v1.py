from collections import Counter

total_5xx = 0
endpoints = Counter()
ips = Counter()

try:
    with open("access-1.log", "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            parts = line.split('"')
            if len(parts) < 3:
                continue

            left_side = parts[0].strip().split()
            request_parts = parts[1].strip().split()
            right_side = parts[2].strip().split()

            try:
                ip = left_side[0]
                path = request_parts[1].split("?")[0]
                status = int(right_side[0])
            except (IndexError, ValueError):
                continue

            if 500 <= status <= 599:
                total_5xx += 1
                endpoints[path] += 1
                ips[ip] += 1

    print(f"Total 5xx responses: {total_5xx}")

    print("Top failing endpoints:")
    for endpoint, count in endpoints.most_common():
        print(f"  {endpoint}: {count}")

    print("Top 5xx client IPs:")
    for ip, count in ips.most_common():
        print(f"  {ip}: {count}")

except FileNotFoundError:
    print("acess.log not found.")