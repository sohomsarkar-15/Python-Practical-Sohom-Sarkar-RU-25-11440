
# Name: Sohom Sarkar
# Roll Number: RU-25-11440
# Unit: 4
# Question Number: Q4.2

import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict

# Step 1: Create CSV file
students = [
    ["Name", "Branch", "Marks"],
    ["Amit", "CSE", 85],
    ["Rahul", "ECE", 72],
    ["Priya", "CSE", 90],
    ["Neha", "IT", 88],
    ["Rohan", "ECE", 65],
    ["Anjali", "IT", 95],
    ["Vikas", "CSE", 78],
    ["Sneha", "ECE", 68],
    ["Karan", "IT", 79],
    ["Pooja", "CSE", 72]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(students)

# Step 2: Read CSV file
student_data = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["Marks"] = int(row["Marks"])
        student_data.append(row)

print("CSV Data:")
for student in student_data:
    print(student)

# Step 3: Calculate overall statistics
marks = [s["Marks"] for s in student_data]

print("\nOVERALL STATISTICS")
print("Mean:", sum(marks) / len(marks))
print("Minimum:", min(marks))
print("Maximum:", max(marks))
print("Count:", len(marks))

# Step 4: Group statistics by branch
branch_data = defaultdict(list)

for student in student_data:
    branch_data[student["Branch"]].append(student["Marks"])

print("\nBRANCH-WISE STATISTICS")

for branch, scores in branch_data.items():
    print("\nBranch:", branch)
    print("Mean:", sum(scores) / len(scores))
    print("Minimum:", min(scores))
    print("Maximum:", max(scores))
    print("Count:", len(scores))

# Step 5: Filter students with marks >= 70
filtered_students = [
    s for s in student_data if s["Marks"] >= 70
]

print("\nStudents scoring 70 or above:")
for student in filtered_students:
    print(student)

# Step 6: Export data to JSON
with open("students.json", "w") as file:
    json.dump(student_data, file, indent=4)

# Step 7: Export data to XML
root = ET.Element("Students")

for student in student_data:
    student_element = ET.SubElement(root, "Student")

    for key, value in student.items():
        child = ET.SubElement(student_element, key)
        child.text = str(value)

tree = ET.ElementTree(root)
tree.write("students.xml", encoding="utf-8", xml_declaration=True)

# Step 8: Generate HTML report
html = """
<html>
<head>
<title>Student Report</title>
</head>
<body>
<h1>Student Performance Report</h1>
<table border="1">
<tr>
<th>Name</th>
<th>Branch</th>
<th>Marks</th>
</tr>
"""

for student in student_data:
    html += f"""
    <tr>
    <td>{student['Name']}</td>
    <td>{student['Branch']}</td>
    <td>{student['Marks']}</td>
    </tr>
    """

html += """
</table>
</body>
</html>
"""

with open("students.html", "w") as file:
    file.write(html)

print("\nAll files generated successfully!")
print("CSV, JSON, XML and HTML files created.")
