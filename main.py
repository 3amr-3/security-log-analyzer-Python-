from collections import Counter

with open("logs.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

total_attempts = 0
successful = 0
failed = 0
ips = []
users_fail = []

for line in lines:
    line = line.strip()
    if not line:
        continue

    parts = [p.strip() for p in line.split(",")]
    if len(parts) != 4:
        continue

    date, username, ip, status = parts
    total_attempts += 1
    ips.append(ip)

    if status == "SUCCESS":
        successful += 1
    elif status == "FAIL":
        failed += 1
        users_fail.append(username)

ip_counter = Counter(ips)
most_repeated_ip = ip_counter.most_common(1)[0][0] if ips else "None"

user_fail_counter = Counter(users_fail)
suspicious_users = [user for user, count in user_fail_counter.items() if count >= 3]

unique_ips = len(set(ips))

print(f"Total Attempts: {total_attempts}")
print(f"Successful Attempts: {successful}")
print(f"Failed Attempts: {failed}")
print(f"Most Repeated IP: {most_repeated_ip}")
print(f"Suspicious Users: {', '.join(suspicious_users) if suspicious_users else 'None'}")
print(f"Unique IP Addresses: {unique_ips}")from collections import Counter

with open("logs.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

total_attempts = 0
successful = 0
failed = 0
ips = []
users_fail = []

for line in lines:
    line = line.strip()
    if not line:
        continue

    parts = [p.strip() for p in line.split(",")]
    if len(parts) != 4:
        continue

    date, username, ip, status = parts
    total_attempts += 1
    ips.append(ip)

    if status == "SUCCESS":
        successful += 1
    elif status == "FAIL":
        failed += 1
        users_fail.append(username)

ip_counter = Counter(ips)
most_repeated_ip = ip_counter.most_common(1)[0][0] if ips else "None"

user_fail_counter = Counter(users_fail)
suspicious_users = [user for user, count in user_fail_counter.items() if count >= 3]

unique_ips = len(set(ips))

print(f"Total Attempts: {total_attempts}")
print(f"Successful Attempts: {successful}")
print(f"Failed Attempts: {failed}")
print(f"Most Repeated IP: {most_repeated_ip}")
print(f"Suspicious Users: {', '.join(suspicious_users) if suspicious_users else 'None'}")
print(f"Unique IP Addresses: {unique_ips}")