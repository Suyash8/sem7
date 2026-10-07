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
Continuous numerical attributes (`price`, `area`, `bedrooms`, `bathrooms`, `stories`, `parking`) have distinct unit scales. Min-Max normalization was applied to rescale all numerical features (including the target variable `price`) to the range $[0, 1]$:

$$X_{\text{norm}} = \frac{X - X_{\text{min}}}{X_{\text{max}} - X_{\text{min}}}$$

#### Summary Statistics (Before vs. After Normalization):
| Feature | Raw Min | Raw Mean | Raw Std | Raw Max | Normalized Min | Normalized Mean | Normalized Max |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Price** (INR) | ₹1,750,000.00 | ₹4,766,729.25 | ₹1,870,439.62 | ₹13,300,000.00 | 0.00 | 0.26 | 1.00 |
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
| **RMSE (Normalized Scale)** | **0.1147** | Root mean squared error on normalized scale $[0, 1]$ (equivalent to ~11.47% relative error). |
| **RMSE (Original Scale Reference)** | **₹1,324,506.96** | Mean prediction error rescaled back to INR (~₹13.25 Lakhs). |
| **Base Intercept** | **0.0414** | Estimated baseline normalized price when all predictor variables are at 0. |

### Feature Coefficients (Ranked by Influence on Normalized Price)
Since all predictors and target are scaled to $[0, 1]$, coefficient magnitudes directly reflect relative importance:

| Feature | Coefficient | Impact Description |
| :--- | :---: | :--- |
| `area` | +0.2973 | Largest contributor; maximum increase in area adds ~0.297 to normalized price. |
| `bathrooms` | +0.2843 | Major value driver; each additional bathroom significantly raises property price. |
| `stories` | +0.1058 | Multi-story properties command strong premium (+0.106 normalized price span). |
| `airconditioning` | +0.0685 | Presence of AC adds ~0.069 to normalized value. |
| `hotwaterheating` | +0.0593 | Water heating system adds ~0.059 to value. |
| `parking` | +0.0584 | Available parking space adds up to ~0.058. |
| `prefarea` | +0.0545 | Located in preferred locality adds ~0.055. |
| `basement` | +0.0338 | Presence of basement adds ~0.034. |
| `bedrooms` | +0.0332 | Additional bedrooms increase price (+0.033). |
| `mainroad` | +0.0319 | Direct connectivity to main road adds ~0.032. |
| `guestroom` | +0.0201 | Guestroom availability adds ~0.020. |
| `furnishingstatus_semi-furnished` | -0.0110 | Minor discount (-0.011) compared to fully furnished. |
| `furnishingstatus_unfurnished` | -0.0358 | Discount (-0.036) compared to fully furnished. |

---

## 4. Generated Artifacts & Plots
1. **`correlation_graph.png`**: Heatmap displaying pairwise Pearson correlation coefficients between all attributes and the target variable `price`.
2. **`normalization.png`**: Histograms with kernel density estimates showing feature distributions before and after Min-Max scaling.
3. **`actual_vs_predicted.png`**: Scatter plot comparing actual property prices against predictions on test data with the ideal $y = x$ reference line.
