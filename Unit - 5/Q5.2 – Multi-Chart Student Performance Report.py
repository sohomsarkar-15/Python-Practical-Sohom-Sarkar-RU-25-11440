
# Name: Sohom Sarkar
# Roll Number: RU-25-11440
# Unit: 5
# Question Number: Q5.2

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Step 1: Create student dataset
data = {
    "Student": [
        "Amit", "Rahul", "Priya", "Neha", "Rohan",
        "Anjali", "Vikas", "Sneha", "Karan", "Pooja",
        "Arjun", "Riya", "Manish", "Simran", "Deepak",
        "Kavya", "Raj", "Meena", "Varun", "Isha"
    ],

    "Maths": [
        85, 70, 92, 78, 65, 95, 80, 88, 72, 90,
        76, 84, 69, 91, 73, 87, 79, 94, 68, 82
    ],

    "Physics": [
        80, 75, 89, 82, 70, 92, 85, 86, 74, 88,
        78, 90, 72, 93, 76, 84, 81, 95, 71, 87
    ],

    "Chemistry": [
        78, 72, 90, 80, 68, 94, 83, 85, 76, 91,
        79, 86, 70, 92, 75, 89, 82, 96, 73, 84
    ],

    "English": [
        88, 82, 95, 85, 76, 90, 87, 92, 80, 94,
        83, 89, 78, 96, 81, 91, 85, 93, 77, 88
    ],

    "Computer": [
        92, 85, 96, 88, 79, 98, 90, 94, 84, 97,
        86, 93, 81, 99, 83, 95, 89, 98, 80, 91
    ]
}

df = pd.DataFrame(data)

# Step 2: Calculate total and percentage
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

# Step 3: Assign grades
def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

print("STUDENT PERFORMANCE DATA")
print(df)

# Step 4: Calculate subject averages
averages = df[subjects].mean()

print("\nSUBJECT AVERAGES")
print(averages)

# Step 5: Save student report
df.to_csv("student_performance.csv", index=False)

# Step 6: Create three charts
fig, axes = plt.subplots(1, 3, figsize=(20, 6))

# Chart 1: Subject Average Bar Chart
bars = axes[0].bar(
    subjects,
    averages,
    label="Average Marks"
)

axes[0].set_title("Subject Average Marks")
axes[0].set_xlabel("Subjects")
axes[0].set_ylabel("Average Marks")
axes[0].legend()
axes[0].grid(axis="y", linestyle="--", alpha=0.5)

axes[0].bar_label(bars, fmt="%.1f")
axes[0].tick_params(axis="x", rotation=45)

# Chart 2: Grade Distribution Pie Chart
grade_counts = df["Grade"].value_counts()

explode = [
    0.1 if grade == grade_counts.idxmax() else 0
    for grade in grade_counts.index
]

axes[1].pie(
    grade_counts.values,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90
)

axes[1].set_title("Student Grade Distribution")

# Chart 3: Percentage Histogram
axes[2].hist(
    df["Percentage"],
    bins=6,
    edgecolor="black",
    label="Students"
)

axes[2].set_title("Student Percentage Distribution")
axes[2].set_xlabel("Percentage")
axes[2].set_ylabel("Number of Students")
axes[2].legend()
axes[2].grid(axis="y", linestyle="--", alpha=0.5)

# Step 7: Save high-resolution chart
plt.tight_layout()

plt.savefig(
    "student_performance_charts.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nStudent report and all charts saved successfully!")
