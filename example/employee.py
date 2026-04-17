import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create employee data using NumPy
emp_id = np.array([101, 102, 103, 104, 105])
name = np.array(["Alice", "Bob", "Charlie", "David", "Eva"])
experience = np.array([2, 5, 3, 6, 4])
salary = np.array([30000, 40000, 35000, 45000, 38000])

# Step 2: Convert to pandas DataFrame
df = pd.DataFrame({
    "Emp_ID": emp_id,
    "Name": name,
    "Experience": experience,
    "Salary": salary
})

# Step 3: Save to CSV file
df.to_csv("employees.csv", index=False)
print("CSV file created successfully!")

# Step 4: Display data
print("\nEmployee Data:")
print(df)

# Step 5: Sort data for line chart
df = df.sort_values("Experience")

# Step 6: Plot Line Chart (Salary vs Experience)
plt.plot(df["Experience"], df["Salary"], marker='o')

plt.xlabel("Experience (Years)")
plt.ylabel("Salary")
plt.title("Salary vs Experience (Line Chart)")

plt.grid()
plt.show()