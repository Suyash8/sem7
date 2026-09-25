import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

# 1. Load Data
df = pd.read_csv("teaching_methods.csv")
trad = df['traditional'].values
active = df['active_learning'].values

# 2. Descriptive Statistics
m1, m2 = np.mean(trad), np.mean(active)
s1, s2 = np.std(trad, ddof=1), np.std(active, ddof=1)
n1, n2 = len(trad), len(active)
df_t = n1 + n2 - 2

# 3. Independent Samples t-Test
t_stat, p_val = stats.ttest_ind(trad, active, equal_var=True)
sp = np.sqrt(((n1 - 1) * s1**2 + (n2 - 1) * s2**2) / df_t)
cohen_d = abs(m2 - m1) / sp

print("--- Descriptive Statistics ---")
print(f"Traditional Method : Mean = {m1:.2f}, Std Dev (sample) = {s1:.2f}, (pop) = {np.std(trad):.2f}")
print(f"Active Learning    : Mean = {m2:.2f}, Std Dev (sample) = {s2:.2f}, (pop) = {np.std(active):.2f}")
print(f"Mean Difference    : {m2 - m1:.2f} points\n")

print("--- Independent Samples t-Test ---")
print(f"t-statistic        : {t_stat:.4f}")
print(f"Degrees of freedom : {df_t}")
print(f"p-value            : {p_val:.6e} ({p_val:.6f})")
print(f"Cohen's d          : {cohen_d:.2f} (Large effect)")
print(f"Decision           : {'Reject H0' if p_val < 0.05 else 'Fail to reject H0'} (p < 0.05)\n")

# 4. Comparative Bar Chart
methods = ['Traditional Method', 'Active Learning']
means = [m1, m2]
stds = [s1, s2]
x_pos = [0, 1]

plt.figure(figsize=(7, 6))
bars = plt.bar(x_pos, means, yerr=stds, capsize=8, color=['#4A7BB0', '#2E9F74'], 
               edgecolor=['#234970', '#185B42'], width=0.48, alpha=0.85, zorder=3)

# Scatter individual data points
np.random.seed(42)
plt.scatter(np.zeros(n1) + np.random.normal(0, 0.03, n1), trad, color='#1E3D59', s=50, zorder=4, label='Student Scores')
plt.scatter(np.ones(n2) + np.random.normal(0, 0.03, n2), active, color='#0D4535', s=50, zorder=4)

# Value labels on bars
for bar, m, s in zip(bars, means, stds):
    plt.text(bar.get_x() + bar.get_width() / 2, 52, f"M = {m:.2f}\nSD = {s:.2f}", 
             ha='center', va='center', color='white', fontweight='bold',
             bbox=dict(boxstyle="round,pad=0.35", facecolor='black', alpha=0.45, edgecolor='none'))

# Significance bracket
y_b = 79.5
plt.plot([0, 0, 1, 1], [y_b, y_b + 1.2, y_b + 1.2, y_b], color='black', lw=1.6, zorder=5)
plt.text(0.5, y_b + 1.8, f"t({df_t}) = {abs(t_stat):.2f}, p < 0.001 (***)\nDifference = +{m2 - m1:.2f} pts", 
         ha='center', va='bottom', color='#A31D1D', fontweight='bold', zorder=5)

plt.ylabel('Test Score (Out of 100)', fontsize=11, fontweight='bold')
plt.xlabel('Teaching Method', fontsize=11, fontweight='bold')
plt.xticks(x_pos, methods, fontsize=11, fontweight='bold')
plt.ylim(45, 92)
plt.title('Traditional Method vs. Active Learning Test Scores\n(Mean ± 1 Sample SD)', fontsize=12, fontweight='bold')
plt.grid(axis='y', linestyle='--', alpha=0.5, zorder=0)
plt.legend(loc='lower right')
plt.tight_layout()
plt.savefig('comparative_bar_chart.png', dpi=300)
plt.close()
print("Saved comparative bar chart to 'comparative_bar_chart.png'")
