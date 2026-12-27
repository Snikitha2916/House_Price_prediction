
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Compare Properties | HomePrice",
    page_icon="⚖️",
    layout="wide"
)

# Load trained model
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "model.pkl"

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

model = load_model()

# Page heading
st.title("⚖️ Compare Properties")
st.write("Compare two properties and discover which offers a lower estimated price.")
st.divider()

# Property input function
def property_form(title, key):

    st.subheader(title)

    area = st.number_input(
        "Area (sq.ft)",
        min_value=500,
        max_value=3500,
        value=1200,
        step=50,
        key=f"area_{key}"
    )

    bedrooms = st.selectbox(
        "Bedrooms",
        [1, 2, 3, 4, 5],
        index=1,
        key=f"bedrooms_{key}"
    )

    bathrooms = st.selectbox(
        "Bathrooms",
        [1, 2, 3, 4],
        index=1,
        key=f"bathrooms_{key}"
    )

    age = st.number_input(
        "Property Age",
        min_value=0,
        max_value=30,
        value=5,
        key=f"age_{key}"
    )

    parking = st.selectbox(
        "Parking Spaces",
        [0, 1, 2, 3],
        index=1,
        key=f"parking_{key}"
    )

    return {
        "Area": area,
        "Bedrooms": bedrooms,
        "Bathrooms": bathrooms,
        "Age": age,
        "Parking": parking
    }

# Two property columns
col1, col2 = st.columns(2)

with col1:
    property_a = property_form("🏠 Property A", "A")

with col2:
    property_b = property_form("🏡 Property B", "B")

st.divider()

# Compare button
if st.button(
    "⚖️ Compare Properties",
    use_container_width=True
):

    # Prepare model inputs
    input_a = pd.DataFrame([{
        "Area_sqft": property_a["Area"],
        "Bedrooms": property_a["Bedrooms"],
        "Bathrooms": property_a["Bathrooms"],
        "Age": property_a["Age"],
        "Parking": property_a["Parking"]
    }])

    input_b = pd.DataFrame([{
        "Area_sqft": property_b["Area"],
        "Bedrooms": property_b["Bedrooms"],
        "Bathrooms": property_b["Bathrooms"],
        "Age": property_b["Age"],
        "Parking": property_b["Parking"]
    }])

    # Predict prices
    price_a = float(model.predict(input_a)[0])
    price_b = float(model.predict(input_b)[0])

    # Save comparison
    st.session_state["comparison"] = {
        "price_a": price_a,
        "price_b": price_b,
        "property_a": property_a,
        "property_b": property_b
    }

# Display comparison
if "comparison" in st.session_state:

    result = st.session_state["comparison"]

    price_a = result["price_a"]
    price_b = result["price_b"]

    st.markdown("## Comparison Results")

    c1, c2 = st.columns(2)

    with c1:
        st.metric(
            "Property A Estimated Price",
            f"₹{price_a:.2f} Lakhs"
        )

    with c2:
        st.metric(
            "Property B Estimated Price",
            f"₹{price_b:.2f} Lakhs"
        )

    # Detailed comparison
    st.markdown("### Property Details")

    comparison_data = pd.DataFrame({
        "Feature": [
            "Area (sq.ft)",
            "Bedrooms",
            "Bathrooms",
            "Property Age",
            "Parking Spaces",
            "Estimated Price (Lakhs)"
        ],
        "Property A": [
            result["property_a"]["Area"],
            result["property_a"]["Bedrooms"],
            result["property_a"]["Bathrooms"],
            result["property_a"]["Age"],
            result["property_a"]["Parking"],
            round(price_a, 2)
        ],
        "Property B": [
            result["property_b"]["Area"],
            result["property_b"]["Bedrooms"],
            result["property_b"]["Bathrooms"],
            result["property_b"]["Age"],
            result["property_b"]["Parking"],
            round(price_b, 2)
        ]
    })

    st.dataframe(
        comparison_data,
        use_container_width=True,
        hide_index=True
    )

    # Price comparison chart
    st.markdown("### Price Comparison")

    chart_data = pd.DataFrame({
        "Property": ["Property A", "Property B"],
        "Estimated Price (Lakhs)": [price_a, price_b]
    })

    st.bar_chart(
        chart_data.set_index("Property")
    )

    # Result
    difference = abs(price_a - price_b)

    st.markdown("### 🏆 Comparison Summary")

    if price_a < price_b:
        st.success(
            f"Property A has a lower estimated price by "
            f"₹{difference:.2f} Lakhs."
        )

    elif price_b < price_a:
        st.success(
            f"Property B has a lower estimated price by "
            f"₹{difference:.2f} Lakhs."
        )

    else:
        st.info("Both properties have the same estimated price.")

    st.caption(
        "This comparison uses your Linear Regression model "
        "trained on simulated housing data. It does not determine "
        "which property is the better investment."
    )

else:
    st.info("Enter the details of both properties and click Compare Properties.")
