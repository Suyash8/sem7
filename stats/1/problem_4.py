import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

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

# Interpretation:
# The heatmap visualizes a 10x10 matrix of numerical values. 
# Darker blue colors represent higher values, while lighter yellow colors represent lower values.
# There are higher concentrations of large values in the 3rd and 9th rows.

plt.savefig('problem_4.png')
