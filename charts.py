import pandas as pd
import matplotlib.pyplot as plt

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

# 1. Histogram
plt.figure(figsize=(6, 4))
plt.hist(df['Marks'], bins=5, edgecolor='black')
plt.title('Distribution of Student Marks')
plt.xlabel('Marks')
plt.ylabel('Students')
plt.show()

# 2. Bar Chart
avg_marks = df.groupby('Department')['Marks'].mean()

plt.figure(figsize=(6, 4))
plt.bar(avg_marks.index, avg_marks.values)
plt.title('Average Marks by Department')
plt.xlabel('Department')
plt.ylabel('Average Marks')
plt.show()

# 3. Scatter Plot
plt.figure(figsize=(6, 4))
plt.scatter(df['StudyHours'], df['Marks'])
plt.title('Study Hours vs Marks')
plt.xlabel('Study Hours')
plt.ylabel('Marks')
plt.show()

# 4. Box Plot
plt.figure(figsize=(6, 4))
plt.boxplot(df['Marks'])
plt.title('Marks Distribution - Box Plot')
plt.ylabel('Marks')
plt.show()