import pandas as pd

students = {
    'Name': ['Gourisankar', 'Mohit', 
              'Ryan', 'James', 'Steve'],
    'Maths': [85, 72, 91, 60, 45],
    'Science': [78, 88, 95, 55, 40],
    'English': [90, 65, 88, 70, 35],
    'Computer': [95, 80, 92, 75, 50]
}

df = pd.DataFrame(students)

# Calculate average
df['Average'] = df[['Maths','Science',
                     'English','Computer']].mean(axis=1)

# Assign grades
def get_grade(avg):
    if avg >= 90:
        return 'A'
    elif avg >= 75:
        return 'B'
    elif avg >= 60:
        return 'C'
    else:
        return 'F'

df['Grade'] = df['Average'].apply(get_grade)

print(df.to_string())
print("\nClass Average:", df['Average'].mean().round(2))
print("Top Student:", df.loc[df['Average'].idxmax(), 'Name'])
print("Needs Help:", df.loc[df['Average'].idxmin(), 'Name'])

# Save to CSV
df.to_csv('results.csv', index=False)
print("\nResults saved to results.csv!")