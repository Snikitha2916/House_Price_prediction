
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Market Insights | HomePrice",
    page_icon="📊",
    layout="wide"
)

# Load dataset
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "dataset.csv"

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

data = load_data()

# Page heading
st.title("📊 Property Market Insights")
st.write(
    "Explore housing data and understand property price patterns "
    "through interactive visualizations."
)

st.divider()

# Dataset information
st.markdown("## Market Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Properties", f"{len(data):,}")
col2.metric(
    "Average Price",
    f"₹{data['Price_Lakhs'].mean():.2f} L"
)
col3.metric(
    "Minimum Price",
    f"₹{data['Price_Lakhs'].min():.2f} L"
)
col4.metric(
    "Maximum Price",
    f"₹{data['Price_Lakhs'].max():.2f} L"
)

st.divider()

# Price distribution
st.markdown("## 🏠 House Price Distribution")

fig1 = px.histogram(
    data,
    x="Price_Lakhs",
    nbins=30,
    title="Distribution of House Prices",
    labels={
        "Price_Lakhs": "Price (Lakhs)"
    },
    color_discrete_sequence=["#398ACB"]
)

fig1.update_layout(
    template="plotly_white",
    xaxis_title="Price (Lakhs)",
    yaxis_title="Number of Properties"
)

st.plotly_chart(fig1, use_container_width=True)

st.divider()

# Area versus price
st.markdown("## 📐 Area vs Property Price")

fig2 = px.scatter(
    data,
    x="Area_sqft",
    y="Price_Lakhs",
    color="Bedrooms",
    size="Bathrooms",
    hover_data=["Age", "Parking"],
    title="Relationship Between Area and Price",
    labels={
        "Area_sqft": "Area (Square Feet)",
        "Price_Lakhs": "Price (Lakhs)",
        "Bedrooms": "Bedrooms"
    },
    color_continuous_scale="Blues"
)

fig2.update_layout(template="plotly_white")

st.plotly_chart(fig2, use_container_width=True)

st.divider()

# Bedroom-wise analysis
st.markdown("## 🛏️ Bedroom-wise Price Analysis")

bedroom_data = (
    data.groupby("Bedrooms")["Price_Lakhs"]
    .mean()
    .reset_index()
)

fig3 = px.bar(
    bedroom_data,
    x="Bedrooms",
    y="Price_Lakhs",
    text_auto=".2f",
    title="Average House Price by Number of Bedrooms",
    labels={
        "Bedrooms": "Number of Bedrooms",
        "Price_Lakhs": "Average Price (Lakhs)"
    },
    color="Price_Lakhs",
    color_continuous_scale="Blues"
)

fig3.update_layout(template="plotly_white")

st.plotly_chart(fig3, use_container_width=True)

st.divider()

# Property area distribution
st.markdown("## 📏 Property Area Analysis")

fig4 = px.box(
    data,
    y="Area_sqft",
    title="Distribution of Property Sizes",
    labels={
        "Area_sqft": "Area (Square Feet)"
    },
    color_discrete_sequence=["#398ACB"]
)

fig4.update_layout(template="plotly_white")

st.plotly_chart(fig4, use_container_width=True)

st.divider()

# Dataset preview
st.markdown("## 📋 Housing Dataset")

with st.expander("View Dataset"):
    st.dataframe(
        data,
        use_container_width=True,
        hide_index=True
    )

# Download dataset
csv = data.to_csv(index=False).encode("utf-8")

st.download_button(
    "⬇️ Download Housing Dataset",
    data=csv,
    file_name="HomePrice_Dataset.csv",
    mime="text/csv"
)

st.divider()

st.info(
    "These insights are generated from 1,000 simulated housing "
    "records created for the HomePrice project. They do not represent "
    "verified real estate market statistics."
)

st.caption("HomePrice | Smart Property Analytics")
