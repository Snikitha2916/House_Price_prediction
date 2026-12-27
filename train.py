import joblib, numpy as np, pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

df = pd.read_csv("housing.csv")
print("Shape:", df.shape)
print("Missing:\n", df.isna().sum()[lambda s: s > 0])

# Clean: drop duplicates and rows where the price was capped at 500,001
df = df.drop_duplicates()
df = df[df.median_house_value < 500001]
print("Shape after cleaning:", df.shape)
print("\nCorrelation with price:\n",
      df.corr(numeric_only=True).median_house_value.sort_values(ascending=False).round(2))

X, y = df.drop(columns="median_house_value"), df.median_house_value
num = X.select_dtypes("number").columns.tolist()
prep = ColumnTransformer([
    ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), num),
    ("cat", OneHotEncoder(handle_unknown="ignore"), ["ocean_proximity"])])
model = make_pipeline(prep, LinearRegression())

Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42)
model.fit(Xtr, ytr)
pred = model.predict(Xte)
print(f"\nMAE : {mean_absolute_error(yte, pred):,.0f}")
print(f"RMSE: {np.sqrt(mean_squared_error(yte, pred)):,.0f}")
print(f"R2  : {r2_score(yte, pred):.3f}")
joblib.dump(model, "model.pkl")
print("Saved model.pkl")
