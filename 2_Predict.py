
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path
from utils.report import generate_report

# Page configuration
st.set_page_config(
    page_title="Predict | HomePrice",
    page_icon="🏡",
    layout="wide"
)

# Load CSS
css_path = Path(__file__).resolve().parent.parent / "assets" / "style.css"

if css_path.exists():
    with open(css_path, "r", encoding="utf-8") as file:
        st.markdown(f"<style>{file.read()}</style>", unsafe_allow_html=True)

# Load trained model
model_path = Path(__file__).resolve().parent.parent / "model.pkl"

@st.cache_resource
def load_model():
    return joblib.load(model_path)

model = load_model()

# Page heading
st.title("🏡 House Price Prediction")
st.write("Estimate your property's price using our Machine Learning model.")

st.divider()

# Property input section
st.subheader("Enter Your Property Details")

col1, col2 = st.columns(2)

with col1:
    area = st.number_input(
        "Area (sq.ft)",
        min_value=500,
        max_value=3500,
        value=1200,
        step=50
    )

    bedrooms = st.selectbox(
        "Number of Bedrooms",
        [1, 2, 3, 4, 5],
        index=1
    )

    bathrooms = st.selectbox(
        "Number of Bathrooms",
        [1, 2, 3, 4],
        index=1
    )

with col2:
    age = st.slider(
        "Property Age (years)",
        min_value=0,
        max_value=30,
        value=5
    )

    parking = st.selectbox(
        "Parking Spaces",
        [0, 1, 2, 3],
        index=1
    )

st.divider()

# Prediction button
if st.button("✨ Predict House Price", use_container_width=True):

    # Prepare input data
    input_data = pd.DataFrame(
        [[area, bedrooms, bathrooms, age, parking]],
        columns=[
            "Area_sqft",
            "Bedrooms",
            "Bathrooms",
            "Age",
            "Parking"
        ]
    )

    # Predict price
    prediction = float(model.predict(input_data)[0])

    # Save prediction in session state
    st.session_state["last_prediction"] = prediction

    if "history" not in st.session_state:
        st.session_state["history"] = []

    st.session_state["history"].append({
        "Area": area,
        "Bedrooms": bedrooms,
        "Bathrooms": bathrooms,
        "Age": age,
        "Parking": parking,
        "Price": prediction
    })

    # Display prediction
    st.success("Your house price prediction is ready!")

    st.markdown("### 💰 Estimated Property Price")

    st.markdown(
        f"""
        <div style="
            background: linear-gradient(120deg, #dff4ff, #ffffff);
            padding: 30px;
            border-radius: 18px;
            text-align: center;
            border: 1px solid #b9e5fa;
        ">
            <h2 style="color: #1675a9; margin-bottom: 5px;">
                ₹ {prediction:.2f} Lakhs
            </h2>
            <p style="color: #52758a;">
                Estimated House Price
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Property summary
    st.subheader("📋 Property Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric("Area", f"{area} sq.ft")
    col2.metric("Bedrooms", bedrooms)
    col3.metric("Bathrooms", bathrooms)

    col1, col2 = st.columns(2)

    col1.metric("Property Age", f"{age} years")
    col2.metric("Parking Spaces", parking)

    st.divider()

    # Generate PDF report
    st.subheader("📄 Download Your Prediction Report")

    report_data = {
        "Area": area,
        "Bedrooms": bedrooms,
        "Bathrooms": bathrooms,
        "Age": age,
        "Parking": parking,
        "Price": prediction
    }

    pdf_bytes = generate_report(report_data)

    st.download_button(
        label="📄 Download Prediction Report",
        data=pdf_bytes,
        file_name="HomePrice_Prediction_Report.pdf",
        mime="application/pdf",
        use_container_width=True
    )

    st.caption(
        "Note: This estimate uses simulated training data "
        "and is not an actual real-estate market valuation."
    )
