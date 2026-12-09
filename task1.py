import pandas as pd
import matplotlib.pyplot as plt

# Read employees CSV file
df = pd.read_csv("employees.csv")

# Clean column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# Identify required columns
id_col = next((c for c in ["id", "employee_id", "employeeid", "emp_id"] if c in df.columns), None)
dept_col = next((c for c in ["department", "dept"] if c in df.columns), None)
salary_col = next((c for c in ["salary"] if c in df.columns), None)

if not all([id_col, dept_col, salary_col]):
    raise ValueError(
        "CSV must contain ID, Department and Salary columns. "
        f"Found: {list(df.columns)}"
    )

# Convert salary and ID to numeric
df[id_col] = pd.to_numeric(df[id_col], errors="coerce")
df[salary_col] = pd.to_numeric(df[salary_col], errors="coerce")
df = df.dropna(subset=[id_col, dept_col, salary_col])

# Requirement 1 & 2: Bar chart
avg_salary = df.groupby(dept_col)[salary_col].mean()

plt.figure(figsize=(8, 5))
bars = plt.bar(avg_salary.index, avg_salary.values)

plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.bar_label(bars, fmt="%.2f")
plt.tight_layout()
plt.savefig("bar_chart.png")
plt.close()

# Requirement 3: Histogram
plt.figure(figsize=(8, 5))
plt.hist(df[salary_col], bins=5, edgecolor="black")

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("histogram.png")
plt.close()

# Requirement 4: Scatter plot
plt.figure(figsize=(8, 5))

for department in df[dept_col].unique():
    department_data = df[df[dept_col] == department]

    plt.scatter(
        department_data[id_col],
        department_data[salary_col],
        label=department
    )

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend(title="Department")
plt.tight_layout()
plt.savefig("scatter_plot.png")
plt.close()

# Requirement 5: Monthly sales line chart
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.figure(figsize=(8, 5))
plt.plot(months, sales, marker="o", label="Monthly Sales")

plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.legend()
plt.tight_layout()
plt.savefig("line_chart.png")
plt.close()

print("All 4 charts created successfully!")
print("1. bar_chart.png")
print("2. histogram.png")
print("3. scatter_plot.png")
print("4. line_chart.png")
