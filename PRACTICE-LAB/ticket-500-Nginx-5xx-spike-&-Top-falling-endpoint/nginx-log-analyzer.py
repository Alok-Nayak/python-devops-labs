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

            split_line = line.split(" ")

            try:
                ip = split_line[0]
                method = split_line[5].lstrip('"')
                status = int(split_line[8])
                path = split_line[6].split("?")[0]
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