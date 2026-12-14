
import json
import csv


def load_servers():
    try:
        with open("servers.json", "r") as file:
            servers = json.load(file)

        return servers

    except FileNotFoundError:
        print("Error: servers.json was not found.")
        return []
servers = load_servers()

# STEP 2: Count running and stopped servers
def count_servers(servers):
    running = 0
    stopped = 0

    for server in servers:
        if server["status"] == "running":
            running += 1

        elif server["status"] == "stopped":
            stopped += 1

    print(f"Servers: {len(servers)}")
    print(f"Running: {running}")
    print(f"Stopped: {stopped}")

servers = load_servers()
count_servers(servers)

# STEP 3: Find servers without owner tags
def missing_owner(servers):
    missing = []

    for server in servers:
        if "owner" not in server["tags"]:
            missing.append(server["name"])

    print("Missing owner tag:", ", ".join(missing))
servers = load_servers()

count_servers(servers)
missing_owner(servers)

# STEP 4: Find servers with high CPU usage
def high_cpu_servers(servers):
    high_cpu = []

    for server in servers:
        if server["cpu"] >= 80:
            high_cpu.append(server)

    print("High CPU (80%+):", ", ".join(
        server["name"] for server in high_cpu
    ))

    return high_cpu
servers = load_servers()

count_servers(servers)
missing_owner(servers)
high_cpu_servers(servers)


# STEP 5: Save high CPU servers to CSV
def save_report(high_cpu):
    with open("report.csv", "w", newline="") as file:
        fieldnames = ["name", "env", "status", "cpu"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for server in high_cpu:
            writer.writerow({
                "name": server["name"],
                "env": server["env"],
                "status": server["status"],
                "cpu": server["cpu"]
            })

    print("Report saved to report.csv")

# MAIN PROGRAM
servers = load_servers()

count_servers(servers)

missing_owner(servers)

high_cpu = high_cpu_servers(servers)

save_report(high_cpu)
