
import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Reproducible sample dataset
np.random.seed(42)

# Generate 1000 sample properties
n = 1000

area = np.random.randint(500, 3500, n)
bedrooms = np.random.randint(1, 6, n)
bathrooms = np.random.randint(1, 5, n)
age = np.random.randint(0, 31, n)
parking = np.random.randint(0, 4, n)

# Simulated house prices in lakhs
price = (
    8
    + area * 0.045
    + bedrooms * 4
    + bathrooms * 3
    - age * 0.5
    + parking * 2
    + np.random.normal(0, 5, n)
)

price = np.maximum(price, 10)

# Create dataset
data = pd.DataFrame({
    "Area_sqft": area,
    "Bedrooms": bedrooms,
    "Bathrooms": bathrooms,
    "Age": age,
    "Parking": parking,
    "Price_Lakhs": price.round(2)
})

# Save dataset
data.to_csv("dataset.csv", index=False)

print("Dataset created successfully!")
print(data.head())

# Features and target
X = data[
    ["Area_sqft", "Bedrooms", "Bathrooms", "Age", "Parking"]
]

y = data["Price_Lakhs"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train Linear Regression
model = LinearRegression()
model.fit(X_train, y_train)

# Evaluate model
predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("\nModel Training Completed!")
print("Mean Absolute Error:", round(mae, 2))
print("R2 Score:", round(r2, 4))

# Save trained model
joblib.dump(model, "model.pkl")

print("\nModel saved successfully as model.pkl")
