import pandas as pd

# Student Dataset
data = {
    'StudentID': [1, 2, 3, 4, 5, 6, 7, 8],
    'Department': ['IT', 'CSE', 'IT', 'ECE',
                   'CSE', 'IT', 'ECE', 'CSE'],
    'StudyHours': [2, 4, 3, 1, 5, 4, 2, 6],
    'Attendance': [75, 90, 82, 60, 95, 88, 70, 98],
    'AssignmentScore': [65, 85, 75, 50, 92, 80, 62, 96],
    'Marks': [58, 82, 70, 45, 90, 78, 55, 94]
}

df = pd.DataFrame(data)

# Task 3: Relationships and Findings

# 1. Correlation Matrix
print("Correlation Matrix:")
print(df[['StudyHours', 'Attendance',
          'AssignmentScore', 'Marks']].corr())

# 2. Department-wise Marks
print("\nDepartment-wise Marks:")
print(df.groupby('Department')['Marks']
      .agg(['count', 'mean', 'median']))

# 3. Display Student Data for Observation
print("\nStudent Data:")
print(df)

# Findings and Limitation
print("\nFindings:")
print("1. CSE has the highest average marks.")
print("2. Study hours and marks have a positive association.")
print("3. Attendance and marks have a positive association.")

print("\nLimitation:")
print("The sample contains only 8 students.")