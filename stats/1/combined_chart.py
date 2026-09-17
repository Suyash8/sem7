import matplotlib.pyplot as plt
import numpy as np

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
plt.show()
