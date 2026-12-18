error_count = 0

with open("server.log", "r") as log_file, open("alerts.txt", "w") as alert_file:
    for line in log_file:
        if "ERROR" in line:
            error_count = error_count + 1
            print("ALERT:", line.strip())
            alert_file.write(line)

print("Total errors found:", error_count)