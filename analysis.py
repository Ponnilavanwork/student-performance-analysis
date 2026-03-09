import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("student_marks.csv")

# Display first rows
print("Dataset Preview:")
print(data.head())

# Calculate average marks
data["Average"] = (data["Math"] + data["Science"] + data["English"]) / 3

print("\nAverage Marks:")
print(data[["Name", "Average"]])

# Find top student
top_student = data.loc[data["Average"].idxmax()]

print("\nTop Student:")
print(top_student)

# Plot graph
plt.bar(data["Name"], data["Average"])
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.title("Student Performance Analysis")
plt.xticks(rotation=45)
plt.show()