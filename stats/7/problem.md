# Practical 7: Customer Segmentation using K-Means Clustering & PCA

## Problem Statement
A retail company has customer data containing Annual Income, Spending Score, Age, and Purchase Frequency. The company wants to identify different groups of customers based on their purchasing behavior to tailor marketing strategies.

### Target Customer Groups:
1. **High-income, high-spending customers**
2. **Low-income, low-spending customers**
3. **High-income, low-spending customers**
4. **Young, frequent purchasers**

---

## Dataset
- **File:** `customer_segmentation_data.csv`
- **Records:** 50 customers
- **Features:**
  - `Customer_ID`: Unique customer identifier
  - `Age`: Age of the customer (years)
  - `Annual_Income`: Annual income (in USD)
  - `Spending_Score`: Retail spending score (1–100)
  - `Purchase_Frequency`: Average purchases per month

---

## Tasks & Objectives
1. **Standardize the features** using `StandardScaler`.
2. **Apply K-Means clustering** to divide customers into different groups as follows:
   - High-income, high-spending customers
   - Low-income, low-spending customers
   - High-income, low-spending customers
   - Young, frequent purchasers
3. Determine a suitable number of clusters using the **Elbow Method**.
4. **Apply Principal Component Analysis (PCA)** to reduce the multidimensional data to 2 principal components.
5. **Create a 2D PCA visualization** where each customer is represented as a point and clusters are distinguished visually.
