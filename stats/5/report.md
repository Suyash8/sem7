# Practical 5: Multiple Linear Regression Report

## 1. Problem Statement
A real estate company wishes to optimize the sale prices of properties in the Delhi region by analyzing factors such as area, bedrooms, bathrooms, stories, parking, and other amenities. The primary objectives are:
1. **Identify the variables affecting house prices** (e.g., area, number of rooms, bathrooms, parking, location attributes).
2. **Create a linear model** that quantitatively relates property prices to these independent features.
3. **Evaluate the predictive accuracy** of the model using statistical metrics ($R^2$ and RMSE).

---

## 2. Methodology & Implementation

The entire pipeline is implemented in [multiple_linear_regression.py](file:///home/illionar/Projects/college/sem7/stats/5/multiple_linear_regression.py) with the following steps:

### Step 1: Data Normalization
Continuous numerical attributes (`area`, `bedrooms`, `bathrooms`, `stories`, `parking`) have distinct unit scales. Min-Max normalization was applied to rescale all numerical features to the range $[0, 1]$:

$$X_{\text{norm}} = \frac{X - X_{\text{min}}}{X_{\text{max}} - X_{\text{min}}}$$

#### Summary Statistics (Before vs. After Normalization):
| Feature | Raw Min | Raw Mean | Raw Std | Raw Max | Normalized Min | Normalized Mean | Normalized Max |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Area** (sq. ft) | 1,650.00 | 5,150.54 | 2,170.14 | 16,200.00 | 0.00 | 0.24 | 1.00 |
| **Bedrooms** | 1.00 | 2.97 | 0.74 | 6.00 | 0.00 | 0.39 | 1.00 |
| **Bathrooms** | 1.00 | 1.29 | 0.50 | 4.00 | 0.00 | 0.10 | 1.00 |
| **Stories** | 1.00 | 1.81 | 0.87 | 4.00 | 0.00 | 0.27 | 1.00 |
| **Parking** | 0.00 | 0.69 | 0.86 | 3.00 | 0.00 | 0.23 | 1.00 |

*Feature distribution comparison is saved to `normalization.png`.*

### Step 2: Categorical to One-Hot Encoding
- Binary categorical features (`mainroad`, `guestroom`, `basement`, `hotwaterheating`, `airconditioning`, `prefarea`) were mapped from `yes`/`no` to `1`/`0`.
- Multi-category variable `furnishingstatus` (`furnished`, `semi-furnished`, `unfurnished`) was dummy encoded using one-hot encoding (`drop_first=True`) to avoid the dummy variable trap, creating:
  - `furnishingstatus_semi-furnished`
  - `furnishingstatus_unfurnished`
  *(Base reference level: `furnished`)*

*Correlation among all variables is visualized in `correlation_graph.png`.*

### Step 3: Data Splitting
The dataset (545 samples) was split into training and testing sets using an 80:20 ratio:
- **Training Set:** 436 samples (80%)
- **Testing Set:** 109 samples (20%)
- `random_state = 42` for reproducibility.

### Step 4: Model Training (scikit-learn)
An Ordinary Least Squares (OLS) `LinearRegression` model was trained on the training partition and evaluated on the unseen test partition.

---

## 3. Results & Model Performance

### Evaluation Metrics
| Metric | Value | Interpretation |
| :--- | :--- | :--- |
| **Pearson $r$** | **0.8210** | Strong positive linear correlation between actual prices ($y$) and predicted prices ($\hat{y}$). |
| **$R^2$ Score** | **0.6529** | Explains **65.29%** of the variance in property sale prices on unseen test data. |
| **RMSE (Original Scale)** | **₹1,324,506.96** | Mean prediction error is approximately ₹13.25 Lakhs. |
| **RMSE (Normalized Scale)** | **0.1147** | Relative root mean squared error over the entire price range. |
| **Base Intercept** | **₹2,228,080.97** | Estimated base property value with all baseline attributes. |

### Feature Coefficients (Ranked by Influence on Price)
Since numerical predictors were scaled to $[0, 1]$ and categorical predictors are binary $\{0, 1\}$, coefficient magnitudes directly reflect feature importance:

| Feature | Coefficient (INR) | Impact Description |
| :--- | :---: | :--- |
| `area` | +₹3,433,346.11 | Largest contributor; scaling from minimum to maximum area adds ~₹34.33 Lakhs. |
| `bathrooms` | +₹3,283,334.36 | Major value driver; each additional bathroom substantially increases price. |
| `stories` | +₹1,222,429.78 | Multi-story properties command strong premium (~₹12.22 Lakhs total span). |
| `airconditioning` | +₹791,426.74 | Presence of AC adds ~₹7.91 Lakhs to property value. |
| `hotwaterheating` | +₹684,649.89 | Water heating system adds ~₹6.85 Lakhs. |
| `parking` | +₹674,525.74 | Available parking space adds up to ~₹6.75 Lakhs. |
| `prefarea` | +₹629,890.57 | Located in preferred locality adds ~₹6.30 Lakhs. |
| `basement` | +₹390,251.18 | Presence of basement adds ~₹3.90 Lakhs. |
| `bedrooms` | +₹383,893.51 | Additional bedrooms increase price (~₹3.84 Lakhs total span). |
| `mainroad` | +₹367,919.95 | Direct connectivity to main road adds ~₹3.68 Lakhs. |
| `guestroom` | +₹231,610.04 | Guestroom availability adds ~₹2.32 Lakhs. |
| `furnishingstatus_semi-furnished` | -₹126,881.82 | Discount of ~₹1.27 Lakhs compared to fully furnished. |
| `furnishingstatus_unfurnished` | -₹413,645.06 | Discount of ~₹4.14 Lakhs compared to fully furnished. |

---

## 4. Generated Artifacts & Plots
1. **`correlation_graph.png`**: Heatmap displaying pairwise Pearson correlation coefficients between all attributes and the target variable `price`.
2. **`normalization.png`**: Histograms with kernel density estimates showing feature distributions before and after Min-Max scaling.
3. **`actual_vs_predicted.png`**: Scatter plot comparing actual property prices against predictions on test data with the ideal $y = x$ reference line.
