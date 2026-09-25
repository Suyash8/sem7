# Practical 6: Independent Samples t-Test Report

## 1. Problem Statement & Research Question

**Research Question:**  
*Do two different teaching methods (Traditional Method vs. Active Learning) produce significantly different test scores?*

The study assesses whether adopting an **Active Learning** pedagogical framework yields a statistically significant difference in student academic performance compared to conventional **Traditional Instruction**.

### Raw Dataset ($N = 20$, $n_1 = 10, n_2 = 10$)
The evaluation was administered across two cohorts of 10 students each:

| Student ID | Traditional Method ($X_1$) | Active Learning ($X_2$) | Score Difference ($X_2 - X_1$) |
| :---: | :---: | :---: | :---: |
| 1 | 62 | 70 | +8 |
| 2 | 65 | 72 | +7 |
| 3 | 58 | 68 | +10 |
| 4 | 70 | 75 | +5 |
| 5 | 64 | 71 | +7 |
| 6 | 60 | 69 | +9 |
| 7 | 67 | 74 | +7 |
| 8 | 63 | 73 | +10 |
| 9 | 61 | 70 | +9 |
| 10 | 66 | 76 | +10 |
| **Sum ($\sum X$)** | **636** | **718** | **+82** |

---

## 2. Statistical Hypotheses

Let $\mu_1$ denote the true population mean score of students instructed under the Traditional Method, and $\mu_2$ denote the true population mean score of students instructed under Active Learning.

* **Null Hypothesis ($H_0$):**  
  There is no significant difference between the mean test scores of the Traditional Method and Active Learning.
  $$H_0: \mu_1 = \mu_2 \quad (\text{or } \mu_1 - \mu_2 = 0)$$

* **Alternative Hypothesis ($H_1$ or $H_a$):**  
  There is a statistically significant difference between the mean test scores produced by the two teaching methods (two-tailed test).
  $$H_1: \mu_1 \neq \mu_2 \quad (\text{or } \mu_1 - \mu_2 \neq 0)$$

* **Significance Level ($\alpha$):** $\alpha = 0.05$ (with two-tailed critical threshold).

---

## 3. Descriptive Statistics

### A. Mean Score Calculation
$$\bar{X} = \frac{\sum_{i=1}^{n} X_i}{n}$$

* **Traditional Method ($\bar{X}_1$):**
  $$\bar{X}_1 = \frac{62 + 65 + 58 + 70 + 64 + 60 + 67 + 63 + 61 + 66}{10} = \frac{636}{10} = \mathbf{63.60}$$

* **Active Learning ($\bar{X}_2$):**
  $$\bar{X}_2 = \frac{70 + 72 + 68 + 75 + 71 + 69 + 74 + 73 + 70 + 76}{10} = \frac{718}{10} = \mathbf{71.80}$$

* **Mean Gain ($\bar{X}_2 - \bar{X}_1$):**
  $$71.80 - 63.60 = \mathbf{+8.20 \text{ points}}$$

---

### B. Standard Deviation Calculation

#### Sum of Squared Deviations ($SS = \sum (X_i - \bar{X})^2$):
* **Traditional Group ($SS_1$):**
  $$\begin{aligned}
  SS_1 &= (62 - 63.6)^2 + (65 - 63.6)^2 + (58 - 63.6)^2 + (70 - 63.6)^2 + (64 - 63.6)^2 \\
       &\quad + (60 - 63.6)^2 + (67 - 63.6)^2 + (63 - 63.6)^2 + (61 - 63.6)^2 + (66 - 63.6)^2 \\
       &= (-1.6)^2 + (1.4)^2 + (-5.6)^2 + (6.4)^2 + (0.4)^2 + (-3.6)^2 + (3.4)^2 + (-0.6)^2 + (-2.6)^2 + (2.4)^2 \\
       &= 2.56 + 1.96 + 31.36 + 40.96 + 0.16 + 12.96 + 11.56 + 0.36 + 6.76 + 5.76 = \mathbf{114.40}
  \end{aligned}$$

* **Active Learning Group ($SS_2$):**
  $$\begin{aligned}
  SS_2 &= (70 - 71.8)^2 + (72 - 71.8)^2 + (68 - 71.8)^2 + (75 - 71.8)^2 + (71 - 71.8)^2 \\
       &\quad + (69 - 71.8)^2 + (74 - 71.8)^2 + (73 - 71.8)^2 + (70 - 71.8)^2 + (76 - 71.8)^2 \\
       &= (-1.8)^2 + (0.2)^2 + (-3.8)^2 + (3.2)^2 + (-0.8)^2 + (-2.8)^2 + (2.2)^2 + (1.2)^2 + (-1.8)^2 + (4.2)^2 \\
       &= 3.24 + 0.04 + 14.44 + 10.24 + 0.64 + 7.84 + 4.84 + 1.44 + 3.24 + 17.64 = \mathbf{63.60}
  \end{aligned}$$

#### Sample Standard Deviation ($s$, Bessel's Correction with $n-1$):
* **Traditional Method ($s_1$):**
  $$s_1 = \sqrt{\frac{SS_1}{n_1 - 1}} = \sqrt{\frac{114.40}{9}} = \sqrt{12.7111} \approx \mathbf{3.5653} \quad (\text{Sample Variance } s_1^2 = 12.7111)$$

* **Active Learning ($s_2$):**
  $$s_2 = \sqrt{\frac{SS_2}{n_2 - 1}} = \sqrt{\frac{63.60}{9}} = \sqrt{7.0667} \approx \mathbf{2.6583} \quad (\text{Sample Variance } s_2^2 = 7.0667)$$

#### Population Standard Deviation ($\sigma$, with $n$):
* Traditional Method ($\sigma_1$): $\sigma_1 = \sqrt{\frac{114.40}{10}} = \sqrt{11.44} \approx \mathbf{3.3823}$
* Active Learning ($\sigma_2$): $\sigma_2 = \sqrt{\frac{63.60}{10}} = \sqrt{6.36} \approx \mathbf{2.5219}$

#### Summary Table:
| Metric | Traditional Method | Active Learning | Combined / Difference |
| :--- | :---: | :---: | :---: |
| **Sample Size ($n$)** | 10 | 10 | $N = 20$ |
| **Mean ($\bar{X}$)** | **63.60** | **71.80** | Difference = **+8.20** |
| **Median** | 63.50 | 71.50 | +8.00 |
| **Sample Variance ($s^2$)** | 12.7111 | 7.0667 | Pooled = 9.8889 |
| **Sample Std Dev ($s$)** | **3.5653** | **2.6583** | Pooled = **3.1447** |
| **Population Std Dev ($\sigma$)** | **3.3823** | **2.5219** | — |
| **Standard Error ($SEM$)** | 1.1274 | 0.8406 | $SE_{\text{diff}} = 1.4063$ |
| **Min - Max Range** | 58 - 70 | 68 - 76 | — |

---

## 4. Assumption Verification

Before executing parametric hypothesis testing, standard assumptions were checked:
1. **Normality (Shapiro-Wilk Test):**
   * Traditional Method: $W = 0.9947, p = 0.9998 > 0.05$ (Normally distributed)
   * Active Learning: $W = 0.9638, p = 0.8285 > 0.05$ (Normally distributed)
2. **Homogeneity of Variance (Levene’s Test):**
   * $F = 0.6207, p = 0.4410 > 0.05$  
   * The assumption of equal variances is met ($p > .05$), validating the standard pooled-variance independent samples t-test.

---

## 5. Independent Samples t-Test Derivation

### Step 1: Degrees of Freedom ($df$)
$$df = n_1 + n_2 - 2 = 10 + 10 - 2 = \mathbf{18}$$

### Step 2: Pooled Variance ($s_p^2$) and Pooled Standard Deviation ($s_p$)
$$s_p^2 = \frac{(n_1 - 1)s_1^2 + (n_2 - 1)s_2^2}{n_1 + n_2 - 2} = \frac{SS_1 + SS_2}{df} = \frac{114.40 + 63.60}{18} = \frac{178.00}{18} = \mathbf{9.8889}$$

$$s_p = \sqrt{s_p^2} = \sqrt{9.8889} \approx \mathbf{3.1447}$$

### Step 3: Standard Error of the Difference ($SE_{\bar{X}_1 - \bar{X}_2}$)
$$SE = s_p \sqrt{\frac{1}{n_1} + \frac{1}{n_2}} = 3.1447 \sqrt{\frac{1}{10} + \frac{1}{10}} = 3.1447 \times \sqrt{0.2} = 3.1447 \times 0.44721 \approx \mathbf{1.4063}$$

### Step 4: Calculation of the t-Statistic
$$t = \frac{\bar{X}_1 - \bar{X}_2}{SE} = \frac{63.60 - 71.80}{1.4063} = \frac{-8.20}{1.4063} \approx \mathbf{-5.8308}$$
*(Or equivalently, taking Active Learning minus Traditional: $t = +5.8308$)*

### Step 5: Critical Value & Decision Rule
* At $\alpha = 0.05$ with $df = 18$ (two-tailed):
  $$t_{\text{crit}} = \pm 2.1009$$
* Decision Rule: Reject $H_0$ if $|t| \ge 2.1009$.
* Since $|-5.8308| = 5.8308 > 2.1009$, the test statistic falls deep into the critical rejection region.
* Critical thresholds for higher confidence:
  * $\alpha = 0.01$: $t_{\text{crit}} = \pm 2.8784 \implies |t| > 2.8784$ (Significant at $99\%$)
  * $\alpha = 0.001$: $t_{\text{crit}} = \pm 3.9216 \implies |t| > 3.9216$ (Significant at $99.9\%$)

### Step 6: 95% Confidence Interval of Difference
$$\text{CI}_{95\%} = (\bar{X}_2 - \bar{X}_1) \pm t_{0.025, 18} \times SE = 8.20 \pm (2.1009 \times 1.4063) = 8.20 \pm 2.9546$$
$$\mathbf{\text{95\% CI: } [5.2454, 11.1546] \text{ points}}$$
Because zero ($0$) is outside this interval, we confirm a statistically significant positive score boost.

### Step 7: Effect Size (Cohen’s $d$ and Hedges' $g$)
$$\text{Cohen's } d = \frac{|\bar{X}_2 - \bar{X}_1|}{s_p} = \frac{8.20}{3.1447} = \mathbf{2.6076}$$
$$\text{Hedges' } g = d \times \left(1 - \frac{3}{4(df) - 1}\right) = 2.6076 \times \left(1 - \frac{3}{71}\right) = \mathbf{2.4974}$$
According to Cohen's guidelines ($d \ge 0.8$ is large), an effect size of **$d = 2.61$** represents an **exceptionally large educational effect**.

---

## 6. Interpretation of the p-value

* **Exact p-value:** $p = 1.5968 \times 10^{-5} \approx \mathbf{0.000016}$ ($p < 0.001$).
* **Statistical Meaning:** The $p$-value represents the probability of observing a difference in sample means of $8.20$ points or greater between the two groups by pure random sampling variation, assuming the null hypothesis were true ($\mu_1 = \mu_2$).
* **Conclusion:** Because $p = 0.000016 \ll \alpha = 0.05$, the probability that this observed difference arose by random chance is roughly **1 in 62,600** ($0.0016\%$). Consequently, we **reject the null hypothesis ($H_0$)** and accept the alternative hypothesis ($H_1$). Active learning produces a statistically significant improvement in academic test performance.

---

## 7. Comparative Visualizations

1. **`comparative_bar_chart.png`**:
   High-resolution bar chart showing mean scores for each teaching method, sample standard deviation error bars, individual student score strip plot overlays, and statistical significance brackets.
   
   ![Comparative Bar Chart](comparative_bar_chart.png)

2. **`score_distributions.png`**:
   Box plot comparing group score medians, interquartile ranges, and paired student progression profiles showing that every single active learning score exceeded the paired baseline score.

   ![Score Distributions](score_distributions.png)

---

## 8. Results Section (139 Words)

> An independent-samples t-test was conducted to determine whether test scores differed between students instructed via traditional teaching methods versus active learning. On average, students in the active learning group achieved higher test scores ($M = 71.80$, $SD = 2.66$) than students taught with the traditional method ($M = 63.60$, $SD = 3.57$). Prior to hypothesis testing, Levene's test verified the assumption of homogeneity of variance ($F = 0.621$, $p = .441$). The independent samples t-test revealed that this 8.20-point performance advantage in favor of active learning was statistically significant, $t(18) = -5.83$, $p < .001$, two-tailed. The associated 95% confidence interval for the difference between means was [5.25, 11.15] points. Furthermore, calculating Cohen’s $d$ yielded a very large effect size ($d = 2.61$). These findings demonstrate that active learning significantly enhances student academic test performance compared to traditional instruction.
