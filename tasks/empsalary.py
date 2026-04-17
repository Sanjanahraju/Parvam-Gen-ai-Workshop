import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

# Step 1: Employee data (fixed)
emp_id = np.arange(101, 116)
names = np.array([
    "Alice","Bob","Charlie","David","Eva",
    "Frank","Grace","Helen","Ian","Jack",
    "Kiran","Lily","Mohan","Nina","Omar"
])

# Step 2: Create DataFrame
df = pd.DataFrame({
    "Emp_ID": emp_id,
    "Name": names
})

# Step 3: Take user input
emp_name = input("Enter employee name: ")
salary_input = float(input("Enter Basic Salary: "))

# Step 4: Search employee
result = df[df["Name"].str.lower() == emp_name.lower()]

if not result.empty:
    index = result.index[0]

    # Step 5: Assign salary dynamically
    df.loc[index, "Basic Salary"] = salary_input
    df.loc[index, "HRA"] = salary_input * 0.20
    df.loc[index, "DA"] = salary_input * 0.10
    df.loc[index, "Net Salary"] = salary_input + (salary_input * 0.20) + (salary_input * 0.10)

    emp = df.loc[index]

    # Step 6: Save CSV
    df.to_csv("employees_updated.csv", index=False)

    # Step 7: Display Salary Slip
    print("\n--- Salary Slip ---")
    print("Employee ID:", emp["Emp_ID"])
    print("Name:", emp["Name"])
    print("Basic Salary:", emp["Basic Salary"])
    print("HRA:", emp["HRA"])
    print("DA:", emp["DA"])
    print("Net Salary:", emp["Net Salary"])

    # Step 8: Generate PDF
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

    print("\nPDF Salary Slip Generated ✅")

    # Step 9: Visualization (only for entered employee)
    plt.plot(
        ["Basic", "HRA", "DA", "Net"],
        [emp["Basic Salary"], emp["HRA"], emp["DA"], emp["Net Salary"]],
        marker='o'
    )

    plt.title("Salary Breakdown")
    plt.xlabel("Components")
    plt.ylabel("Amount")
    plt.grid()

    plt.show()

else:
    print("Employee not found ❌")