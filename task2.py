import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Sample dataset
data = {
    "Department": ["CSE", "ECE", "EEE", "MECH", "CIVIL"],
    "Students": [120, 90, 70, 60, 50],
    "Placement %": [85, 78, 72, 65, 60]
}

df = pd.DataFrame(data)
print("Dataset:\n", df)

# ---- Step 1: Ask questions ----
print("\nQuestions to explore:")
print("1. Which department has the highest number of students?")
print("2. Which department has the best placement percentage?")
print("3. Is there a correlation between number of students and placements?")

# ---- Step 2: Explore structure ----
print("\nData Types:\n", df.dtypes)
print("\nSummary Statistics:\n", df.describe())

# ----------- Visualization 1: Bar Chart ---------------
plt.figure(figsize=(8, 5))
sns.barplot(x="Department", y="Students", data=df, palette="viridis")
plt.title("Number of Students per Department")
plt.xlabel("Department")
plt.ylabel("Number of Students")
plt.show()

# ----------- Visualization 2: Line Chart --------------
plt.figure(figsize=(8, 5))
sns.lineplot(x="Department", y="Placement %", data=df, marker="o", color="red")
plt.title("Placement Percentage by Department")
plt.xlabel("Department")
plt.ylabel("Placement %")
plt.show()

# ----------- Visualization 3: Heatmap -----------------
plt.figure(figsize=(6, 4))
sns.heatmap(df.select_dtypes(include="number").corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()
