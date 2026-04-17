import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create 15 employee data
emp_id = np.arange(101, 116)
names = np.array([
    "Alice","Bob","Charlie","David","Eva",
    "Frank","Grace","Helen","Ian","Jack",
    "Kiran","Lily","Mohan","Nina","Omar"
])

basic_salary = np.array([30000,40000,35000,45000,38000,
                         42000,39000,41000,37000,36000,
                         43000,44000,46000,47000,48000])

# Step 2: Calculate salary details
hra = basic_salary * 0.20
da = basic_salary * 0.10
net_salary = basic_salary + hra + da

# Step 3: Create DataFrame
df = pd.DataFrame({
    "Emp_ID": emp_id,
    "Name": names,
    "Basic Salary": basic_salary,
    "HRA": hra,
    "DA": da,
    "Net Salary": net_salary
})

# Step 4: Save to CSV
df.to_csv("employees_15.csv", index=False)

# Step 5: Take user input
emp_name = input("Enter employee name: ")

# Step 6: Search employee (case insensitive)
result = df[df["Name"].str.lower() == emp_name.lower()]

# Step 7: Display salary slip
if not result.empty:
    print("\n--- Salary Slip ---")
    print("Employee ID:", result.iloc[0]["Emp_ID"])
    print("Name:", result.iloc[0]["Name"])
    print("Basic Salary:", result.iloc[0]["Basic Salary"])
    print("HRA:", result.iloc[0]["HRA"])
    print("DA:", result.iloc[0]["DA"])
    print("Net Salary:", result.iloc[0]["Net Salary"])
else:
    print("Employee not found ❌")

# Step 8: Visualization
df_sorted = df.sort_values("Basic Salary")

plt.plot(df_sorted["Basic Salary"], df_sorted["Net Salary"], marker='o')
plt.xlabel("Basic Salary")
plt.ylabel("Net Salary")
plt.title("Salary Trend")
plt.grid()
plt.show()
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

# Inside your if block (after finding employee)
if not result.empty:
    emp = result.iloc[0]

    doc = SimpleDocTemplate("salary_slip.pdf")
    styles = getSampleStyleSheet()

    content = []
    content.append(Paragraph("<b>Salary Slip</b>", styles['Title']))
    content.append(Spacer(1, 12))

    content.append(Paragraph(f"Employee ID: {emp['Emp_ID']}", styles['Normal']))
    content.append(Paragraph(f"Name: {emp['Name']}", styles['Normal']))
    content.append(Paragraph(f"Basic Salary: {emp['Basic Salary']}", styles['Normal']))
    content.append(Paragraph(f"HRA: {emp['HRA']}", styles['Normal']))
    content.append(Paragraph(f"DA: {emp['DA']}", styles['Normal']))
    content.append(Paragraph(f"Net Salary: {emp['Net Salary']}", styles['Normal']))

    doc.build(content)

    print("Salary slip generated as PDF ")