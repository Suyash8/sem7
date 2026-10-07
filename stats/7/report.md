# Practical 7: Customer Segmentation using K-Means Clustering

## 1. Overview & Objectives
A retail company has customer data containing `Annual Income`, `Spending Score`, `Age`, and `Purchase Frequency`. The goal is to identify distinct customer behavioral segments to optimize marketing and customer retention.

---

## 2. Methodology & Implementation

### Step 1: Feature Standardization (`StandardScaler`)
Since features like `Annual_Income` (ranging from \$22,000 to \$105,000) and `Spending_Score` (1 to 100) operate on drastically different numerical scales, Euclidean distance measurements in K-Means would be dominated by income without scaling. 

All features were standardized using z-score normalization:
$$z = \frac{x - \mu}{\sigma}$$

### Step 2: Optimal Number of Clusters (Elbow Method)
K-Means was executed for $K \in [1, 8]$ on the standardized dataset. Within-cluster sum of squares (Inertia) was tracked:
- $K = 1$: Inertia = $200.00$
- $K = 2$: Inertia = $57.48$
- $K = 3$: Inertia = $27.63$
- **$K = 4$**: **Inertia = $19.53$** *(Elbow Point)*
- $K = 5$: Inertia = $15.37$

The elbow curve exhibits a distinct leveling off after $K = 4$, confirming 4 natural clusters in the data.

---

## 3. Customer Segments (K-Means Results)

| Cluster | Segment Description | Customers ($N$) | Mean Age | Mean Annual Income | Mean Spending Score | Mean Purchase Freq |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **0** | **Moderate-Income / Low-Spending Customers** | 13 | 39.3 yrs | \$63,615.38 | 43.08 | 8.38 / mo |
| **1** | **Young, Frequent Purchasers** | 17 | 25.59 yrs | \$33,235.29 | 80.65 | 17.76 / mo |
| **2** | **High-Income, Low-Spending Customers** | 12 | 49.67 yrs | \$93,583.33 | 24.67 | 3.83 / mo |
| **3** | **High-Income, High-Spending Customers** | 8 | 31.13 yrs | \$60,125.00 | 67.13 | 12.88 / mo |

---

## 4. Visualizations
1. **`elbow_curve.png`**: Inertia vs. $K$ showing the optimal elbow inflection at $K = 4$.
2. **`kmeans_clusters.png`**: 2D scatter plot of Annual Income vs. Spending Score with colored cluster groups and inverted centroid coordinates.
