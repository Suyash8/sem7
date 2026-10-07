import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.preprocessing import MinMaxScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Load data
data = pd.read_csv("Housing.csv")

print("Records:", len(data))
print("Features:", len(data.columns))
print("Missing values:", data.isnull().sum().sum())

# Normalize numerical features (including price)
num_cols = ['price', 'area', 'bedrooms', 'bathrooms', 'stories', 'parking']
scaler = MinMaxScaler()
data[num_cols] = scaler.fit_transform(data[num_cols])

# Convert categorical values
binary_cols = ['mainroad', 'guestroom', 'basement',
               'hotwaterheating', 'airconditioning', 'prefarea']

for col in binary_cols:
    data[col] = data[col].map({'yes': 1, 'no': 0})

data = pd.get_dummies(data, columns=['furnishingstatus'], drop_first=True)

# Split data
X = data.drop('price', axis=1)
y = data['price']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Linear Regression
model = LinearRegression()
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Results
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print("\nResults:")
print("RMSE (Normalized):", round(rmse, 4))
print("R² Score:", round(r2, 4))

# Scatter plot + trend line
plt.scatter(y_test, y_pred, alpha=0.7, label="Actual vs Predicted")

m, b = np.polyfit(y_test, y_pred, 1)
x = np.array([y_test.min(), y_test.max()])
plt.plot(x, m*x + b, color="red", label="Trend Line")

plt.xlabel("Actual Price (Normalized [0, 1])")
plt.ylabel("Predicted Price (Normalized [0, 1])")
plt.title("Actual vs Predicted House Prices (Normalized)")
plt.legend()
plt.grid(True)
plt.show()