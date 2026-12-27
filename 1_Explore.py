
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Explore Properties | HomePrice",
    page_icon="🏘️",
    layout="wide"
)

# Load trained model
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "model.pkl"

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

model = load_model()

# Sample property data for demonstration
properties = [
    {
        "name": "Modern Family Apartment",
        "location": "Chennai",
        "type": "Apartment",
        "area": 1200,
        "bedrooms": 2,
        "bathrooms": 2,
        "age": 5,
        "parking": 1,
        "image": "https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?w=800"
    },
    {
        "name": "Elegant Family Villa",
        "location": "Bangalore",
        "type": "Villa",
        "area": 2200,
        "bedrooms": 4,
        "bathrooms": 3,
        "age": 3,
        "parking": 2,
        "image": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=800"
    },
    {
        "name": "Cozy City Home",
        "location": "Coimbatore",
        "type": "House",
        "area": 950,
        "bedrooms": 2,
        "bathrooms": 1,
        "age": 8,
        "parking": 1,
        "image": "https://images.unsplash.com/photo-1600566753086-00f18fb6b3ea?w=800"
    },
    {
        "name": "Luxury Modern Residence",
        "location": "Hyderabad",
        "type": "Villa",
        "area": 2800,
        "bedrooms": 5,
        "bathrooms": 4,
        "age": 2,
        "parking": 3,
        "image": "https://images.unsplash.com/photo-1600047509807-ba8f99d2cdde?w=800"
    },
    {
        "name": "Compact Urban Apartment",
        "location": "Chennai",
        "type": "Apartment",
        "area": 750,
        "bedrooms": 1,
        "bathrooms": 1,
        "age": 10,
        "parking": 0,
        "image": "https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?w=800"
    },
    {
        "name": "Premium Independent House",
        "location": "Bangalore",
        "type": "House",
        "area": 1800,
        "bedrooms": 3,
        "bathrooms": 2,
        "age": 4,
        "parking": 2,
        "image": "https://images.unsplash.com/photo-1600607687920-4e2a09cf159d?w=800"
    }
]

# Predict prices using the trained model
for p in properties:
    features = pd.DataFrame([{
        "Area_sqft": p["area"],
        "Bedrooms": p["bedrooms"],
        "Bathrooms": p["bathrooms"],
        "Age": p["age"],
        "Parking": p["parking"]
    }])

    p["price"] = float(model.predict(features)[0])

# Heading
st.title("🏘️ Explore Properties")
st.write("Discover beautiful homes and explore their estimated values.")
st.divider()

# Search and filters
st.markdown("### Find Your Perfect Home")

c1, c2, c3 = st.columns(3)

with c1:
    search = st.selectbox(
        "Select Location",
        ["All Locations", "Chennai", "Bangalore",
         "Coimbatore", "Hyderabad"]
    )

with c2:
    property_type = st.selectbox(
        "Property Type",
        ["All Types", "Apartment", "Villa", "House"]
    )

with c3:
    bedrooms = st.selectbox(
        "Bedrooms",
        ["Any", "1", "2", "3", "4", "5"]
    )

# Filter properties
filtered = properties.copy()

if search != "All Locations":
    filtered = [
        p for p in filtered if p["location"] == search
    ]

if property_type != "All Types":
    filtered = [
        p for p in filtered if p["type"] == property_type
    ]

if bedrooms != "Any":
    filtered = [
        p for p in filtered if p["bedrooms"] == int(bedrooms)
    ]

st.divider()

st.markdown("### Available Properties")

st.caption(f"{len(filtered)} demonstration properties found")

# Display property cards
if filtered:

    for i in range(0, len(filtered), 2):

        cols = st.columns(2)

        for j, col in enumerate(cols):

            if i + j >= len(filtered):
                break

            p = filtered[i + j]

            with col:

                st.image(
                    p["image"],
                    use_container_width=True
                )

                st.subheader(p["name"])

                st.write("📍", p["location"])
                st.write(
                    f"🏠 {p['type']} | "
                    f"🛏️ {p['bedrooms']} Bedrooms"
                )

                st.write(
                    f"📐 {p['area']} sq.ft | "
                    f"🚿 {p['bathrooms']} Bathrooms"
                )

                st.markdown(
                    f"### ₹{p['price']:.2f} Lakhs"
                )

                st.caption(
                    "Experimental ML estimate based on simulated data"
                )

                if st.button(
                    "❤️ Add to Favourites",
                    key=f"favorite_{i+j}",
                    use_container_width=True
                ):

                    if "favorites" not in st.session_state:
                        st.session_state.favorites = []

                    if not any(
                        x["name"] == p["name"]
                        for x in st.session_state.favorites
                    ):
                        st.session_state.favorites.append(p)
                        st.success("Added to Favourites!")

                    else:
                        st.info("Already in Favourites!")

                st.write("")

else:
    st.info("No properties match your selected filters.")

st.divider()

st.caption(
    "HomePrice | Property listings are illustrative demonstrations, "
    "not verified real estate listings or market valuations."
)

