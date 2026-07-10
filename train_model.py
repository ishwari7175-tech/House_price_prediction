import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Load dataset
df = pd.read_csv("dataset/Bengaluru_House_Data.csv")

print("First 5 rows:")
print(df.head())

# Create BHK column from 'size'
df["bhk"] = df["size"].str.extract(r"(\d+)").astype(float)

# Keep required columns
df = df[["total_sqft", "bath", "balcony", "bhk", "price"]]

# Remove missing values
df.dropna(inplace=True)

# Convert total_sqft to numeric
df["total_sqft"] = pd.to_numeric(df["total_sqft"], errors="coerce")

# Remove rows where total_sqft couldn't be converted
df.dropna(inplace=True)

# Features and target
X = df[["total_sqft", "bath", "balcony", "bhk"]]
y = df["price"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Evaluate
rmse = mean_squared_error(y_test, y_pred) ** 0.5
r2 = r2_score(y_test, y_pred)

print("\nModel Performance")
print(f"RMSE: {rmse:.2f}")
print(f"R² Score: {r2:.2f}")

# Save model
os.makedirs("models", exist_ok=True)
joblib.dump(model, "models/house_price_model.pkl")

print("\nModel saved successfully!")