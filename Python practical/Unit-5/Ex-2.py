
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create student dataset of 25 students
data = {
    "Name": [
        "Aman", "Anjali", "Rahul", "Priya", "Rohit",
        "Sneha", "Vikas", "Neha", "Karan", "Pooja",
        "Arjun", "Riya", "Manish", "Simran", "Aditya",
        "Kavita", "Sahil", "Meena", "Varun", "Nisha",
        "Deepak", "Anu", "Mohit", "Komal", "Ravi"
    ],

    "Python": [
        85, 90, 65, 78, 45, 92, 55, 70, 88, 60,
        75, 95, 40, 82, 68, 72, 58, 87, 50, 80,
        93, 62, 77, 48, 84
    ],

    "Java": [
        80, 95, 60, 75, 50, 88, 58, 72, 90, 65,
        78, 92, 45, 85, 70, 68, 55, 89, 52, 83,
        90, 64, 76, 48, 86
    ],

    "Maths": [
        90, 85, 70, 80, 48, 95, 60, 75, 82, 62,
        78, 98, 42, 88, 72, 74, 56, 91, 54, 85,
        96, 66, 79, 50, 89
    ],

    "English": [
        75, 88, 68, 82, 55, 90, 62, 78, 85, 70,
        80, 94, 50, 87, 73, 76, 60, 92, 58, 84,
        91, 69, 81, 53, 86
    ],

    "Science": [
        88, 92, 72, 85, 52, 96, 65, 80, 90, 68,
        82, 97, 48, 89, 75, 78, 61, 93, 56, 87,
        95, 70, 83, 55, 90
    ]
}

df = pd.DataFrame(data)

# Step 2: Calculate total marks
subjects = ["Python", "Java", "Maths", "English", "Science"]

df["Total"] = df[subjects].sum(axis=1)

# Step 3: Calculate percentage
df["Percentage"] = df["Total"] / 5

# Step 4: Assign grades
def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

print("STUDENT PERFORMANCE REPORT:")
print(df)

# Step 5: Calculate subject averages
subject_average = df[subjects].mean()

print("\nSUBJECT-WISE AVERAGES:")
print(subject_average)

# Step 6: Calculate grade distribution
grade_count = df["Grade"].value_counts()

print("\nGRADE DISTRIBUTION:")
print(grade_count)

# Step 7: Bar Chart - Average marks of subjects
plt.figure(figsize=(9, 6))

bars = plt.bar(
    subject_average.index,
    subject_average.values,
    label="Average Marks"
)

# Add value labels
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 0.5,
        f"{height:.2f}",
        ha="center"
    )

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 110)
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.savefig("subject_average.png", dpi=300)
plt.show()

# Step 8: Pie Chart - Grade distribution
plt.figure(figsize=(8, 7))

explode = [0.1 if value == grade_count.max() else 0
           for value in grade_count.values]

plt.pie(
    grade_count.values,
    labels=grade_count.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90
)

plt.title("Student Grade Distribution")
plt.legend(grade_count.index, title="Grades")

plt.savefig("grade_distribution.png", dpi=300)
plt.show()

# Step 9: Histogram - Overall percentage distribution
plt.figure(figsize=(9, 6))

plt.hist(
    df["Percentage"],
    bins=6,
    edgecolor="black",
    label="Students"
)

plt.title("Distribution of Overall Student Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.savefig("percentage_histogram.png", dpi=300)
plt.show()

# Step 10: Save student report
df.to_csv("student_performance.csv", index=False)

print("\nAll charts and student reports saved successfully!")