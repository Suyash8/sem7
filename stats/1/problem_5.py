import matplotlib.pyplot as plt

languages = ['Python', 'Java', 'C++', 'MATLAB', 'R', 'Others']
students = [35, 20, 15, 12, 8, 10]

plt.figure(figsize=(8, 8))
plt.pie(students, labels=languages, autopct='%1.1f%%', startangle=140, 
        colors=['#ff9999','#66b3ff','#99ff99','#ffcc99','#c2c2f0','#ffb3e6'])
plt.title('Student Preference for Programming Languages')
plt.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.
plt.savefig('problem_5.png')
