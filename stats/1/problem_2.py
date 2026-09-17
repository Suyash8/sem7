import matplotlib.pyplot as plt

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
plt.savefig('problem_2.png')
