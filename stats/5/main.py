import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

data_path = "Housing.csv"
housing = pd.read_csv(data_path)

print(f"Total Records : {housing.shape[0]}")
print(f"Total Features: {housing.shape[1]}")
print(f"Missing Values: {housing.isnull().sum().sum()}\n")


# 1. Data Normalization
numerical_features = ['price', 'area', 'bedrooms', 'bathrooms', 'stories', 'parking']

scaler = MinMaxScaler()
housing_normalized = housing.copy()
housing_normalized[numerical_features] = scaler.fit_transform(housing[numerical_features])

# 2. Categorical to One-Hot Encoding
binary_cols = ['mainroad', 'guestroom', 'basement', 'hotwaterheating', 'airconditioning', 'prefarea']
housing_normalized[binary_cols] = housing_normalized[binary_cols].apply(lambda col: col.map({'yes': 1, 'no': 0}))

housing_encoded = pd.get_dummies(housing_normalized, columns=['furnishingstatus'], drop_first=True, dtype=int)

# 3. Data Splitting
X = housing_encoded.drop('price', axis=1)
y = housing_encoded['price']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Linear Regression Model
model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

pearson_r = np.corrcoef(y_test, y_pred)[0, 1]
r2 = r2_score(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

# Inverse transform for original INR reference
price_min = housing['price'].min()
price_max = housing['price'].max()
rmse_inr = rmse * (price_max - price_min)

print(f"Intercept (Base Price) : {model.intercept_:.4f}")
print(f"Pearson r              : {pearson_r:.4f}")
print(f"R-squared (R2 Score)   : {r2:.4f} ({r2 * 100:.2f}% of variance explained)")
print(f"RMSE (Normalized Scale): {rmse:.4f}")
print(f"RMSE (Original Scale)  : INR {rmse_inr:,.2f} (~INR {rmse_inr/1e5:.2f} Lakhs)\n")

# Correlation Graph: Actual (y) vs Predicted (y_hat)
plt.figure(figsize=(8, 6))
plt.scatter(y_test, y_pred, color='steelblue', alpha=0.75, edgecolors='black', linewidths=0.5, label='Data Points')

# Best fit line (correlation line)
m, b = np.polyfit(y_test, y_pred, 1)
x_line = np.linspace(y_test.min(), y_test.max(), 100)
plt.plot(x_line, m * x_line + b, color='darkred', linewidth=1.8, label=f'Best Fit Line (r = {pearson_r:.3f})')

# Perfect fit reference line
min_val = min(y_test.min(), y_pred.min())
max_val = max(y_test.max(), y_pred.max())
plt.plot([min_val, max_val], [min_val, max_val], color='gray', linestyle='--', linewidth=1.2, label=r'Perfect Fit ($y = \hat{y}$)')

plt.title(r'Correlation Graph: Actual ($y$) vs Predicted ($\hat{y}$)', fontsize=13)
plt.xlabel(r'Actual Price $y$ (Normalized [0, 1])', fontsize=11)
plt.ylabel(r'Predicted Price $\hat{y}$ (Normalized [0, 1])', fontsize=11)
plt.legend()
plt.grid(True, linestyle=':', alpha=0.6)
plt.annotate(f'Pearson $r = {pearson_r:.4f}$\n$R^2 = {r2:.4f}$\nRMSE = {rmse:.4f}', 
             xy=(0.05, 0.78), xycoords='axes fraction',
             bbox=dict(boxstyle='round,pad=0.4', facecolor='white', edgecolor='gray', alpha=0.9))
plt.tight_layout()
plt.savefig('actual_vs_predicted.png', dpi=300)
plt.close()

