
import datetime
from collections import Counter

# Step 1: Generate Server Log File

logs = [
    "2026-12-17 09:00:00 INFO Server started successfully",
    "2026-12-17 09:01:00 INFO User login successful",
    "2026-12-17 09:02:00 WARNING High memory usage detected",
    "2026-12-17 09:03:00 ERROR Database connection failed",
    "2026-12-17 09:04:00 INFO Request processed successfully",
    "2026-12-17 09:05:00 INFO User logout successful",
    "2026-12-17 09:06:00 WARNING CPU usage is high",
    "2026-12-17 09:07:00 ERROR File not found",
    "2026-12-17 09:08:00 INFO Server running normally",
    "2026-12-17 09:09:00 INFO Request completed",
    "2026-12-17 09:10:00 WARNING Disk space is low",
    "2026-12-17 09:11:00 ERROR Network connection failed",
    "2026-12-17 09:12:00 INFO User login successful",
    "2026-12-17 09:13:00 INFO Data saved successfully",
    "2026-12-17 09:14:00 WARNING Memory limit reached",
    "2026-12-17 09:15:00 ERROR Server response failed",
    "2026-12-17 09:16:00 INFO Backup completed",
    "2026-12-17 09:17:00 INFO Request processed successfully",
    "2026-12-17 09:18:00 WARNING Slow response detected",
    "2026-12-17 09:19:00 ERROR Database error occurred"
]

with open("server.log", "w") as file:
    for line in logs:
        file.write(line + "\n")

print("Server log file created successfully!")


# Step 2: Read Log File

with open("server.log", "r") as file:
    content = file.read()

lines = content.splitlines()

# Step 3: Calculate Statistics

total_lines = len(lines)
total_words = len(content.split())
total_characters = len(content)

severity = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

words = []

for line in lines:

    parts = line.split()

    for level in severity:
        if level in parts:
            severity[level] += 1

    words.extend(
        word.lower().strip(".,!?;:")
        for word in parts
    )

# Step 4: Top 5 Frequent Words

frequency = Counter(words)

top_words = frequency.most_common(5)


# Step 5: Generate Report

with open("report.txt", "w") as file:

    file.write("===== SERVER LOG ANALYSIS REPORT =====\n")

    file.write("Total Lines: " + str(total_lines) + "\n")

    file.write("Total Words: " + str(total_words) + "\n")

    file.write("Total Characters: " + str(total_characters) + "\n")

    file.write("\nSeverity Count:\n")

    for level, count in severity.items():
        file.write(level + ": " + str(count) + "\n")

    file.write("\nTop 5 Frequent Words:\n")

    for word, count in top_words:
        file.write(word + ": " + str(count) + "\n")


# Step 6: Append Execution Timestamp

with open("audit.txt", "a") as file:

    file.write(
        "Program executed at: "
        + str(datetime.datetime.now())
        + "\n"
    )


# Step 7: Display Report

print("\n===== LOG ANALYSIS REPORT =====")

print("Total Lines:", total_lines)
print("Total Words:", total_words)
print("Total Characters:", total_characters)

print("\nSeverity Count:")

for level, count in severity.items():
    print(level, ":", count)

print("\nTop 5 Frequent Words:")

for word, count in top_words:
    print(word, ":", count)

print("\nReport saved in report.txt")
print("Timestamp saved in audit.txt")
