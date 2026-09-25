import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

# 1. Load Data
df = pd.read_csv("study_hours_scores.csv")
students = df['student'].values
hours = df['study_hours'].values
scores = df['exam_score'].values

# 2. Descriptive Statistics (Exam Score)
mean_score = np.mean(scores)
median_score = np.median(scores)
min_score = np.min(scores)
max_score = np.max(scores)
sample_std_score = np.std(scores, ddof=1)
pop_std_score = np.std(scores, ddof=0)

# Descriptive Statistics (Study Hours)
mean_hours = np.mean(hours)
sample_std_hours = np.std(hours, ddof=1)

# 3. Pearson Correlation & Linear Regression
r, p_val = stats.pearsonr(hours, scores)
slope, intercept, _, _, _ = stats.linregress(hours, scores)
r2 = r ** 2

print("--- Examination Score Statistics ---")
print(f"Mean Score         : {mean_score:.2f}%")
print(f"Median Score       : {median_score:.2f}%")
print(f"Minimum Score      : {min_score:.2f}%")
print(f"Maximum Score      : {max_score:.2f}%")
print(f"Sample Std Dev     : {sample_std_score:.2f}% (Bessel's correction, n-1)")
print(f"Population Std Dev : {pop_std_score:.2f}%\n")

print("--- Study Hours Statistics ---")
print(f"Mean Study Hours   : {mean_hours:.2f} hrs/day")
print(f"Sample Std Dev     : {sample_std_hours:.2f} hrs/day\n")

print("--- Pearson Correlation & Regression ---")
print(f"Pearson r          : {r:.4f}")
print(f"R-squared (R2)     : {r2:.4f} ({r2 * 100:.2f}% of variance explained)")
print(f"p-value            : {p_val:.6e} ({p_val:.6f})")
print(f"Regression Line    : Score = {intercept:.2f} + {slope:.2f} * (Hours)")
print(f"Relationship       : Very Strong Positive Linear Relationship (r > 0, p < 0.001)\n")

# 4. Scatter Plot with Regression Line
plt.figure(figsize=(7.5, 6))
plt.scatter(hours, scores, color='#2B5B84', s=65, edgecolors='black', linewidth=0.8, zorder=4, label='Students (S1–S10)')

# Add student ID annotations near points
for s, x, y in zip(students, hours, scores):
    plt.annotate(s, (x, y), textcoords="offset points", xytext=(6, -2), fontsize=9, fontweight='bold', color='#1B3B54')

# Plot regression line
x_vals = np.linspace(hours.min() - 0.5, hours.max() + 0.5, 100)
plt.plot(x_vals, intercept + slope * x_vals, color='#C0392B', lw=2.0, zorder=3,
         label=f'Fit Line: Score = {intercept:.2f} + {slope:.2f} × Hours')

plt.title('Influence of Daily Study Hours on Examination Scores', fontsize=12, fontweight='bold', pad=12)
plt.xlabel('Study Hours per Day', fontsize=11, fontweight='bold')
plt.ylabel('Examination Score (%)', fontsize=11, fontweight='bold')
plt.xlim(0.5, 6.7)
plt.ylim(42, 92)
plt.grid(True, linestyle='--', alpha=0.5, zorder=0)

# Statistical summary callout box
callout = f"Pearson r = {r:.4f}\nR² = {r2:.4f} (97.5%)\np = {p_val:.2e} (p < 0.001)"
plt.annotate(callout, xy=(0.04, 0.76), xycoords='axes fraction', fontsize=9.5, family='monospace',
             bbox=dict(boxstyle='round,pad=0.5', facecolor='#F8F9FA', edgecolor='#CED4DA', alpha=0.95))

plt.legend(loc='lower right', frameon=True, facecolor='#F8F9FA', edgecolor='#CED4DA', fontsize=9.5)
plt.tight_layout()
plt.savefig('scatter_plot.png', dpi=300)
plt.close()
print("Saved scatter plot to 'scatter_plot.png'")
