
import csv
import json
import xml.etree.ElementTree as ET

# Step 1: Create CSV File

records = [
    [101, "Anchal", "CSE", 85, "Pass"],
    [102, "Rahul", "IT", 75, "Pass"],
    [103, "Priya", "CSE", 90, "Pass"],
    [104, "Aman", "ECE", 60, "Pass"],
    [105, "Neha", "IT", 45, "Fail"],
    [106, "Riya", "CSE", 95, "Pass"],
    [107, "Karan", "ECE", 70, "Pass"],
    [108, "Pooja", "IT", 80, "Pass"],
    [109, "Rohit", "ECE", 55, "Fail"],
    [110, "Sneha", "CSE", 88, "Pass"]
]

with open("students.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow(["ID", "Name", "Branch", "Score", "Status"])

    writer.writerows(records)

print("CSV File Created Successfully!")


# Step 2: Read CSV File

data = []

with open("students.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        row["ID"] = int(row["ID"])
        row["Score"] = float(row["Score"])

        data.append(row)


# Step 3: Calculate Statistics

scores = [student["Score"] for student in data]

mean = sum(scores) / len(scores)

minimum = min(scores)

maximum = max(scores)

print("\n===== SUMMARY STATISTICS =====")

print("Total Records:", len(data))
print("Mean Score:", mean)
print("Minimum Score:", minimum)
print("Maximum Score:", maximum)


# Step 4: Group Statistics

groups = {}

for student in data:

    branch = student["Branch"]

    if branch not in groups:
        groups[branch] = []

    groups[branch].append(student["Score"])


print("\n===== BRANCH STATISTICS =====")

for branch, marks in groups.items():

    print(branch,
          "Count:", len(marks),
          "Mean:", sum(marks) / len(marks),
          "Min:", min(marks),
          "Max:", max(marks))


# Step 5: Filter Records

filtered = []

for student in data:

    if student["Score"] >= 70:
        filtered.append(student)

print("\n===== FILTERED RECORDS =====")

for student in filtered:
    print(student)


# Step 6: Export JSON

with open("students.json", "w") as file:

    json.dump(filtered, file, indent=4)

print("\nJSON File Created!")


# Step 7: Export XML

root = ET.Element("Students")

for student in filtered:

    student_element = ET.SubElement(root, "Student")

    for key, value in student.items():

        child = ET.SubElement(student_element, key)

        child.text = str(value)

tree = ET.ElementTree(root)

ET.indent(tree, space="    ")

tree.write("students.xml",
           encoding="utf-8",
           xml_declaration=True)

print("XML File Created!")


# Step 8: Generate HTML Report

with open("students.html", "w") as file:

    file.write("""
    <html>
    <head>
    <title>Student Report</title>

    <style>
    body {
        font-family: Arial;
        background-color: lightgray;
    }

    table {
        border-collapse: collapse;
        width: 80%;
    }

    th, td {
        border: 1px solid black;
        padding: 10px;
        text-align: center;
    }

    th {
        background-color: lightblue;
    }
    </style>

    </head>

    <body>

    <h2>Student Performance Report</h2>

    <table>

    <tr>
    <th>ID</th>
    <th>Name</th>
    <th>Branch</th>
    <th>Score</th>
    <th>Status</th>
    </tr>
    """)

    for student in filtered:

        file.write("<tr>")

        for key in ["ID", "Name", "Branch", "Score", "Status"]:

            file.write("<td>" + str(student[key]) + "</td>")

        file.write("</tr>")

    file.write("""
    </table>
    </body>
    </html>
    """)

print("HTML Report Created Successfully!")

print("\nETL Pipeline Completed Successfully!")
