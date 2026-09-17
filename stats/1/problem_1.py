import matplotlib.pyplot as plt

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
plt.savefig('problem_1.png')
