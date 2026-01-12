import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)
data = {
    'Name': ['Aarav', 'Vivaan', 'Diya', 'Saira', 'Kabir'],
    'Maths': np.random.randint(60, 100, 5),
    'Science': np.random.randint(60, 100, 5),
    'English': np.random.randint(60, 100, 5),
    'History': np.random.randint(60, 100, 5)
}

df = pd.DataFrame(data)
df.to_csv('student_marks.csv', index=False)

print(df)

try:
    df = pd.read_csv('student_marks.csv')
    df.set_index('Name', inplace=True)
    print(df)
except FileNotFoundError:
    print("Error: File not found.")
    exit()

print("\nSubject Statistics:")
subject_stats = df.agg(['mean', 'max', 'min'])
print(subject_stats.round(2))

plt.figure(figsize=(10, 6))

df[['Maths', 'Science']].plot(kind='bar', figsize=(10, 6))

plt.title('Student Marks Comparison: Maths vs Science')
plt.ylabel('Marks Scored')
plt.xlabel('Student Name')
plt.xticks(rotation=0)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.legend(title='Subjects')

plt.tight_layout()
plt.show()
