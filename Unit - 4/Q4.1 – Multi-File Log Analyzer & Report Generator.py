# Name: Shreeya Rewatkar
# Roll No: RU-25-11389
# Unit: 4
# Question: 4.1
# Multi-File Log Analyzer & Report Generator

from datetime import datetime
from collections import Counter

logs = [
    "2026-12-18 09:00:00 INFO Server started successfully",
    "2026-12-18 09:01:00 INFO User logged in",
    "2026-12-18 09:02:00 WARNING Memory usage is high",
    "2026-12-18 09:03:00 ERROR Database connection failed",
    "2026-12-18 09:04:00 INFO Server running normally",
    "2026-12-18 09:05:00 INFO File uploaded successfully",
    "2026-12-18 09:06:00 WARNING Disk space is low",
    "2026-12-18 09:07:00 ERROR Login failed",
    "2026-12-18 09:08:00 INFO User logged out",
    "2026-12-18 09:09:00 INFO Backup completed",
    "2026-12-18 09:10:00 WARNING High CPU usage",
    "2026-12-18 09:11:00 ERROR Server timeout",
    "2026-12-18 09:12:00 INFO New user registered",
    "2026-12-18 09:13:00 INFO Data saved successfully",
    "2026-12-18 09:14:00 WARNING Network is slow",
    "2026-12-18 09:15:00 ERROR File not found",
    "2026-12-18 09:16:00 INFO Server restarted",
    "2026-12-18 09:17:00 INFO User logged in",
    "2026-12-18 09:18:00 WARNING Memory usage is high",
    "2026-12-18 09:19:00 ERROR Database error"
]

with open("server.log", "w") as file:
    for line in logs:
        file.write(line + "\n")

with open("server.log", "r") as file:
    data = file.readlines()

total_lines = len(data)
total_words = 0
total_characters = 0

severity = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

word_count = Counter()

for line in data:
    total_words += len(line.split())
    total_characters += len(line)

    for level in severity:
        if level in line:
            severity[level] += 1

    for word in line.lower().split():
        word = word.strip(".,!?;:")
        if word:
            word_count[word] += 1

top_words = word_count.most_common(5)

report = open("report.txt", "w")

report.write("===== SERVER LOG ANALYSIS REPORT =====\n")
report.write("Total Lines: " + str(total_lines) + "\n")
report.write("Total Words: " + str(total_words) + "\n")
report.write("Total Characters: " + str(total_characters) + "\n")

report.write("\n===== SEVERITY COUNT =====\n")

for level, count in severity.items():
    report.write(level + ": " + str(count) + "\n")

report.write("\n===== TOP 5 FREQUENT WORDS =====\n")

for word, count in top_words:
    report.write(word + ": " + str(count) + "\n")

report.close()

with open("audit.txt", "a") as file:
    file.write("Program executed at: " + str(datetime.now()) + "\n")

print("===== SERVER LOG ANALYSIS =====")
print("Total Lines:", total_lines)
print("Total Words:", total_words)
print("Total Characters:", total_characters)

print("\n===== SEVERITY COUNT =====")

for level, count in severity.items():
    print(level, ":", count)

print("\n===== TOP 5 FREQUENT WORDS =====")

for word, count in top_words:
    print(word, ":", count)

print("\nReport saved successfully in report.txt")
print("Execution time saved in audit.txt")


