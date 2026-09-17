import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Line Chart
tests = ['Test 1', 'Test 2', 'Test 3', 'Test 4', 'Test 5']
student_a = [62, 68, 75, 78, 85]
student_b = [70, 72, 69, 76, 82]
student_c = [55, 60, 64, 70, 78]
plt.figure(figsize=(8, 5))
plt.plot(tests, student_a, label='Student A', marker='o')
plt.plot(tests, student_b, label='Student B', marker='s')
plt.plot(tests, student_c, label='Student C', marker='^')
plt.title('Student Scores over 5 Tests')
plt.xlabel('Tests')
plt.ylabel('Scores')
plt.legend()
plt.grid(True)
# plt.show()
plt.savefig('problem_1.png')

# Scatter Plot
study_hours_a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
marks_a = [45, 50, 55, 62, 68, 73, 78, 84, 88, 92]
study_hours_b = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
marks_b = [40, 48, 52, 58, 65, 70, 74, 79, 84, 89]
study_hours_c = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
marks_c = [42, 46, 51, 57, 63, 69, 75, 81, 86, 91]
plt.figure(figsize=(8, 5))
plt.scatter(study_hours_a, marks_a, label='Student A', color='blue', marker='o')
plt.scatter(study_hours_b, marks_b, label='Student B', color='red', marker='s')
plt.scatter(study_hours_c, marks_c, label='Student C', color='green', marker='^')
plt.title('Study Hours vs Marks')
plt.xlabel('Study Hours')
plt.ylabel('Marks')
plt.legend()
plt.grid(True)
# plt.show()
plt.savefig('problem_2.png')

# Histogram
age = [1,1,2,3,3,5,7,8,9,10,
10,11,11,13,13,15,16,17,18,18,
18,19,20,21,21,23,24,24,25,25,
25,25,26,26,26,27,27,27,27,27,
29,30,30,31,33,34,34,34,35,36,
36,37,37,38,38,39,40,41,41,42,
43,44,45,45,46,47,48,48,49,50,
51,52,53,54,55,55,56,57,58,60,
61,63,64,65,66,68,70,71,72,74,
75,77,81,83,84,87,89,90,90,91]
plt.figure(figsize=(10, 6))
counts, bins, patches = plt.hist(age, bins=10, edgecolor='black')

max_count_index = np.argmax(counts)
max_count = counts[max_count_index]
max_bin_center = (bins[max_count_index] + bins[max_count_index + 1]) / 2

plt.annotate(f'Highest Frequency\n({int(max_count)})', 
             xy=(max_bin_center, max_count), 
             xytext=(max_bin_center, max_count + 1.5),
             ha='center',
             arrowprops=dict(facecolor='red', arrowstyle='->', lw=1.5))

plt.title('Age Distribution of 100 Individuals')
plt.xlabel('Age')
plt.ylabel('Frequency')
plt.grid(axis='y', alpha=0.75)
# plt.show()
plt.savefig('problem_3.png')

# Heatmap
data = np.array([
    [136, 137, 115, 102, 135, 46, 28, 69, 177, 61],
    [95, 186, 157, 172, 175, 179, 93, 147, 162, 135],
    [196, 142, 46, 42, 165, 28, 74, 24, 49, 67],
    [163, 80, 155, 46, 37, 161, 166, 139, 161, 50],
    [35, 141, 152, 53, 178, 39, 61, 82, 67, 57],
    [173, 140, 6, 46, 73, 42, 178, 47, 80, 16],
    [64, 105, 75, 173, 99, 161, 173, 133, 30, 114],
    [46, 24, 187, 48, 99, 172, 168, 125, 67, 151],
    [191, 139, 50, 162, 197, 152, 127, 27, 30, 112],
    [60, 44, 70, 38, 93, 89, 11, 73, 18, 119]
])
plt.figure(figsize=(10, 8))
sns.heatmap(data=data, annot=True, fmt="d", cmap="YlGnBu")
plt.title('Heatmap of Data Values')
# plt.show()
plt.savefig('problem_4.png')

# Pie Chart
languages = ['Python', 'Java', 'C++', 'MATLAB', 'R', 'Others']
students = [35, 20, 15, 12, 8, 10]
plt.figure(figsize=(8, 8))
plt.pie(students, labels=languages, autopct='%1.1f%%', startangle=140, 
        colors=['#ff9999','#66b3ff','#99ff99','#ffcc99','#c2c2f0','#ffb3e6'])
plt.title('Student Preference for Programming Languages')
plt.axis('equal')
# plt.show()
plt.savefig('problem_5.png')

# Combined Bar and Line Chart
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
sales = np.random.randint(100, 500, 6)
sat = np.random.uniform(70, 100, 6).round(1)

fig, ax1 = plt.subplots(figsize=(10, 5))
ax1.bar(months, sales, color='skyblue', label='Sales (Units)')
ax1.set_ylabel('Sales (Units)')

ax2 = ax1.twinx()
ax2.plot(months, sat, color='red', marker='o', lw=2, label='Satisfaction (%)')
ax2.set_ylabel('Satisfaction (%)')

fig.legend(loc='upper right', bbox_to_anchor=(0.9, 0.88))
plt.title('Monthly Sales vs Satisfaction')
ax1.grid(True, alpha=0.5)
# plt.show()
plt.savefig('problem_6.png')