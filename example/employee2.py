import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create employee data
employees = [
    {"ID": 1, "Name": "Alice", "Department": "HR", "Salary": 50000},
    {"ID": 2, "Name": "Bob", "Department": "IT", "Salary": 75000},
    {"ID": 3, "Name": "Charlie", "Department": "Finance", "Salary": 60000},
    {"ID": 4, "Name": "Diana", "Department": "IT", "Salary": 80000},
    {"ID": 5, "Name": "Eve", "Department": "HR", "Salary": 55000}
]

# Step 2: Convert to DataFrame and save as CSV
df = pd.DataFrame(employees)
df.to_csv("employees.csv", index=False)
print("CSV file saved as 'employees.csv'")

# Step 3: Plot a bar graph of salaries
plt.figure(figsize=(8, 4))
plt.bar(df["Name"], df["Salary"], color='skyblue')
plt.title("Employee Salaries")
plt.xlabel("Employee Name")
plt.ylabel("Salary ($)")
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.savefig("employee_salaries.png")  # Save the graph as PNG
plt.show()