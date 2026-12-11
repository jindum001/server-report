import json  
import sys   
import csv   

CPU_THRESHOLD = 80     


def load_servers(path):
    try:
        with open(path) as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: {path} was not found.")
        sys.exit(1)




def count_by_status(servers):
    running = 0
    stopped = 0
    for server in servers:
        if server["status"] == "running":
            running += 1
        elif server["status"] == "stopped":
            stopped += 1
    return running, stopped 




servers = load_servers("servers.json")
running, stopped = count_by_status(servers)

print(f"Servers: {len(servers)}")
print(f"Running: {running}")
print(f"Stopped: {stopped}")



def find_missing_owner(servers):
    missing = []
    for server in servers:
        if "owner" not in server.get("tags", {}):
            missing.append(server["name"])
    return missing

missing_owner = find_missing_owner(servers)
print(f"Missing owner tag: {', '.join(missing_owner)}")




def find_high_cpu(servers, threshold=CPU_THRESHOLD):
    flagged = []
    for server in servers:
        if server["cpu"] >= threshold:
            flagged.append(server)
    return flagged

high_cpu = find_high_cpu(servers)
print(f"High CPU (80%+): {', '.join(s['name'] for s in high_cpu)}")



def save_report(servers, path):
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "env", "status", "cpu"])
        for server in servers:
            writer.writerow([server["name"], server["env"], server["status"], server["cpu"]])


save_report(high_cpu, "report.csv")
print("Report saved to report.csv")





