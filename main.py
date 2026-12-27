import pandas as pd

# Load employee dataset
data = pd.read_excel("data/raw/employee_train.xlsx")

# Display first 5 rows
print(data.head())

# Display dataset information
print("\nDataset Information:")
print(data.info())

# Display number of rows and columns
print("\nDataset Shape:")
print(data.shape)

# Check missing values
print("\nMissing Values:")
print(data.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(data.duplicated().sum())

# Basic salary statistics
print("\nSalary Statistics:")
print(data["Salary"].describe())

# Save processed dataset
data.to_excel("data/processed/employee_cleaned.xlsx", index=False)

print("\nCleaned dataset saved successfully!")

# Average salary by job designation

salary_by_job = data.groupby("Designation")["Salary"].mean()

salary_by_job = salary_by_job.sort_values(ascending=False)

print("\nTop 10 Highest-Paying Job Designations:")
print(salary_by_job.head(10))

# Average salary by city

salary_by_city = data.groupby("JobCity")["Salary"].mean()

salary_by_city = salary_by_city.sort_values(ascending=False)

print("\nTop 10 Highest-Paying Cities:")
print(salary_by_city.head(10))

import matplotlib.pyplot as plt

# Top 10 highest-paying job designations
top_jobs = salary_by_job.head(10)

plt.figure(figsize=(12, 6))

top_jobs.plot(kind="bar", color="skyblue")

plt.title("Top 10 Highest-Paying Job Designations")
plt.xlabel("Job Designation")
plt.ylabel("Average Annual Salary (INR)")

plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig("data/processed/top_jobs_salary.png")

plt.show()

# Top 10 highest-paying cities
plt.figure(figsize=(10, 6))

salary_by_city.head(10).plot(kind="bar")

plt.title("Top 10 Highest-Paying Cities")
plt.xlabel("Job City")
plt.ylabel("Average Annual Salary (INR)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig("data/processed/top_cities_salary.png")
plt.show()