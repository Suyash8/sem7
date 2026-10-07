import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import MinMaxScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

data_path = 'Housing.csv'
housing = pd.read_csv(data_path)

print("Dataset Overview:")
print(f"Total Records : {housing.shape[0]}")
print(f"Total Features: {housing.shape[1]}")
print(f"Missing Values: {housing.isnull().sum().sum()}\n")

# 1. Data Normalization
numerical_features = ['price', 'area', 'bedrooms', 'bathrooms', 'stories', 'parking']

print("--- 1. DATA NORMALIZATION ---")
stats_before = housing[numerical_features].describe().T[['min', 'mean', 'std', 'max']]
print("Before Scaling:")
print(stats_before.round(2))

scaler = MinMaxScaler()
housing_normalized = housing.copy()
housing_normalized[numerical_features] = scaler.fit_transform(housing[numerical_features])

stats_after = housing_normalized[numerical_features].describe().T[['min', 'mean', 'std', 'max']]
print("\nAfter Min-Max Normalization [0, 1]:")
print(stats_after.round(2))

# Normalization comparison plot
fig, axes = plt.subplots(len(numerical_features), 2, figsize=(11, 14))
for idx, col in enumerate(numerical_features):
    sns.histplot(housing[col], kde=True, ax=axes[idx, 0], color='royalblue')
    axes[idx, 0].set_title(f'{col} (Raw)')
    axes[idx, 0].set_xlabel('')

    sns.histplot(housing_normalized[col], kde=True, ax=axes[idx, 1], color='teal')
    axes[idx, 1].set_title(f'{col} (Min-Max Scaled)')
    axes[idx, 1].set_xlabel('')

plt.suptitle('Feature Distributions: Raw vs Normalized', fontsize=14, y=1.00)
plt.tight_layout()
plt.savefig('normalization.png', dpi=300)
plt.close()
print("Saved normalization distribution plot to 'normalization.png'\n")

# 2. Categorical to One-Hot Encoding
print("--- 2. CATEGORICAL ENCODING ---")
binary_cols = ['mainroad', 'guestroom', 'basement', 'hotwaterheating', 'airconditioning', 'prefarea']
housing_normalized[binary_cols] = housing_normalized[binary_cols].apply(lambda col: col.map({'yes': 1, 'no': 0}))

housing_encoded = pd.get_dummies(housing_normalized, columns=['furnishingstatus'], drop_first=True, dtype=int)
print(f"Encoded feature columns ({len(housing_encoded.columns) - 1} predictors):")
print(list(housing_encoded.columns.drop('price')), "\n")

# Correlation Heatmap
plt.figure(figsize=(12, 8))
correlation_matrix = housing_encoded.corr()
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5, cbar_kws={'shrink': 0.8})
plt.title('Correlation Matrix: Housing Variables and Price', fontsize=14, pad=12)
plt.tight_layout()
plt.savefig('correlation_graph.png', dpi=300)
plt.close()
print("Saved correlation heatmap to 'correlation_graph.png'\n")

# 3. Data Splitting
print("--- 3. DATA SPLITTING ---")
X = housing_encoded.drop('price', axis=1)
y = housing_encoded['price']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(f"Train Set: {X_train.shape[0]} samples")
print(f"Test Set : {X_test.shape[0]} samples\n")

# 4. Linear Regression Model
print("--- 4. MULTIPLE LINEAR REGRESSION MODEL ---")
model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

r2 = r2_score(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

# Inverse transform for original scale reference
price_min = housing['price'].min()
price_max = housing['price'].max()
rmse_original = rmse * (price_max - price_min)

print("--- MODEL REPORT ---")
print(f"Intercept (Base Price) : {model.intercept_:.4f}")
print(f"R-squared (R2 Score)   : {r2:.4f} ({r2 * 100:.2f}% of variance explained)")
print(f"RMSE (Normalized Scale): {rmse:.4f}")
print(f"RMSE (Original Scale)  : INR {rmse_original:,.2f} (~INR {rmse_original/1e5:.2f} Lakhs)\n")

# Feature Coefficients (Impact on Normalized Price)
coefficients = pd.DataFrame({
    'Feature': X.columns,
    'Coefficient': model.coef_
}).sort_values(by='Coefficient', ascending=False)

print("Feature Coefficients (Ranked by Impact on Normalized House Price):")
for _, row in coefficients.iterrows():
    print(f"  {row['Feature']:<32}: {row['Coefficient']:>10.4f}")

# Actual vs Predicted Plot
plt.figure(figsize=(8, 6))
plt.scatter(y_test, y_pred, color='steelblue', alpha=0.75, edgecolors='black', linewidth=0.5)
min_val = min(y_test.min(), y_pred.min())
max_val = max(y_test.max(), y_pred.max())
plt.plot([min_val, max_val], [min_val, max_val], color='red', linestyle='--', linewidth=1.5, label='Perfect Fit (y = x)')

plt.title('Actual vs Predicted House Prices (Normalized)', fontsize=13)
plt.xlabel('Actual Price (Normalized [0, 1])', fontsize=11)
plt.ylabel('Predicted Price (Normalized [0, 1])', fontsize=11)
plt.legend()
plt.grid(True, linestyle=':', alpha=0.6)
plt.annotate(f'$R^2 = {r2:.3f}$\nRMSE = {rmse:.4f}\n(~INR {rmse_original/1e5:.2f}L)', 
             xy=(0.05, 0.82), xycoords='axes fraction',
             bbox=dict(boxstyle='round,pad=0.4', facecolor='white', edgecolor='gray', alpha=0.9))
plt.tight_layout()
plt.savefig('actual_vs_predicted.png', dpi=300)
plt.close()
print("\nSaved actual vs predicted plot to 'actual_vs_predicted.png'")
