import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="House Price Predictor")

@st.cache_resource
def load_model():
    return joblib.load("model.pkl")

st.title("House Price Predictor")
st.caption("Estimates the median house value of a California district (1990 census data).")

with st.form("inputs"):
    a, b = st.columns(2)
    income = a.number_input("Median income (in $10,000s)", 0.5, 15.0, 3.5)
    age = b.number_input("Median house age (years)", 1, 52, 29)
    rooms = a.number_input("Total rooms in district", 2, 40000, 2100)
    bedrooms = b.number_input("Total bedrooms in district", 1, 6500, 430)
    population = a.number_input("Population", 3, 36000, 1170)
    households = b.number_input("Households", 1, 6100, 410)
    latitude = a.number_input("Latitude", 32.5, 42.0, 34.26)
    longitude = b.number_input("Longitude", -124.4, -114.3, -118.49)
    ocean = st.selectbox("Ocean proximity",
                         ["<1H OCEAN", "INLAND", "NEAR OCEAN", "NEAR BAY", "ISLAND"])
    submitted = st.form_submit_button("Predict price")

if submitted:
    row = pd.DataFrame([{
        "longitude": longitude, "latitude": latitude, "housing_median_age": age,
        "total_rooms": rooms, "total_bedrooms": bedrooms, "population": population,
        "households": households, "median_income": income, "ocean_proximity": ocean}])
    price = load_model().predict(row)[0]
    if price > 0:
        st.success(f"Estimated price: ${price:,.0f}")
    else:
        st.warning("These values are outside what the model can estimate. Try typical values.")
