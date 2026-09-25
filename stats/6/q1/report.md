# Practical 6 - Question 1: Research Report
## Influence of Daily Study Hours on Examination Performance

---

### 1. Objective
The primary objective of this empirical study is to investigate whether the number of daily study hours has a significant influence on undergraduate students' examination scores. Specifically, the investigation evaluates the direction, strength, and predictive capacity of the relationship between study duration ($X$) and academic achievement ($Y$).

---

### 2. Method
A quantitative observational design was employed with a sample of $N = 10$ undergraduate students ($S_1$ through $S_{10}$). For each participant:
- **Independent Variable ($X$):** Average daily study time (measured in hours/day).
- **Dependent Variable ($Y$):** Examination performance (measured as a percentage score out of 100%).

Data analysis was conducted using Python ([correlation_analysis.py](file:///home/illionar/Projects/college/sem7/stats/6/q1/correlation_analysis.py)) with `scipy.stats`, `pandas`, and `numpy`. The statistical methodology comprised:
1. **Descriptive Statistics:** Evaluation of central tendency (mean, median), dispersion (standard deviation, minimum, maximum, variance) for examination scores and study hours.
2. **Bivariate Correlation Analysis:** Computation of the Pearson product-moment correlation coefficient ($r$) and its two-tailed significance ($p$-value).
3. **Ordinary Least Squares (OLS) Linear Regression:** Modeling the functional relationship $\hat{Y} = \beta_0 + \beta_1 X$ and coefficient of determination ($R^2$).
4. **Graphical Visualization:** A scatter plot with the fitted regression line and confidence metrics.

---

### 3. Results

#### A. Descriptive Statistics for Examination Scores and Study Hours
| Variable | Mean | Median | Minimum | Maximum | Sample Std Dev ($s$) | Pop Std Dev ($\sigma$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Exam Score (%)** | **66.20%** | **66.00%** | **48.00%** | **85.00%** | **12.45%** | **11.81%** |
| **Study Hours/Day** | **3.50 hrs** | **3.50 hrs** | **1.00 hr** | **6.00 hrs** | **1.58 hrs** | **1.50 hrs** |

*Note: Sample standard deviations are calculated using Bessel's correction ($n-1 = 9$).*

#### B. Correlation and Regression Parameters
- **Sum of Products $\sum (X - \bar{X})(Y - \bar{Y})$:** $175.00$
- **Sum of Squares for $X$ ($\sum (X - \bar{X})^2$):** $22.50$
- **Sum of Squares for $Y$ ($\sum (Y - \bar{Y})^2$):** $1395.60$
- **Pearson Correlation Coefficient ($r$):**
  $$r = \frac{175.00}{\sqrt{22.50 \times 1395.60}} = \frac{175.00}{177.2033} = \mathbf{0.9876}$$
- **Statistical Significance:** $t = 17.77, df = 8, p = 1.03 \times 10^{-7} \ (< .001)$
- **Coefficient of Determination ($R^2$):**
  $$R^2 = (0.9876)^2 = \mathbf{0.9753} \quad (97.53\%)$$
- **Fitted Regression Model:**
  $$\text{Exam Score (\%)} = 38.98 + 7.78 \times (\text{Study Hours})$$

#### C. Scatter Plot
The relationship and fitted linear trajectory are illustrated below:

![Scatter Plot](scatter_plot.png)

---

### 4. Interpretation
1. **Direction of Relationship:**  
   The Pearson correlation coefficient is strongly positive ($r = +0.9876$). This confirms a **positive linear relationship**, meaning that higher daily study hours are systematically paired with higher examination scores.
2. **Strength of Relationship:**  
   With $|r| = 0.9876$, the association is **exceptionally strong** (near-perfect linearity, far exceeding the conventional benchmark of $|r| \ge 0.70$ for strong correlations).
3. **Explained Variance ($R^2$):**  
   The coefficient of determination $R^2 = 0.9753$ reveals that **97.53% of the total variance in students' examination scores is directly attributable to differences in daily study hours**, leaving only 2.47% to external or unmeasured factors (e.g., prior knowledge, exam stress).
4. **Predictive Rate:**  
   The regression slope indicates that for each additional hour of daily study, examination performance is expected to rise by an estimated **7.78 percentage points**. The $p$-value ($p < .001$) rules out random sampling fluctuation as a cause.

---

### 5. Conclusion
The findings offer strong statistical evidence that daily study duration heavily and positively influences undergraduate examination performance. Increasing daily study time leads to consistent, substantial gains in academic test scores. Consequently, academic support interventions emphasizing structured, dedicated daily study habits are strongly recommended to maximize student success.
