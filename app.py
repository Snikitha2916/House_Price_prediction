
import streamlit as st
from pathlib import Path

# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="Home Lens | Smart Property Estimator",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------
# LOAD CUSTOM CSS
# -------------------------------

css_path = Path(__file__).parent / "assets" / "style.css"

if css_path.exists():
    with open(css_path, encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
# HIDE STREAMLIT DEFAULT SIDEBAR NAVIGATION

st.markdown("""
<style>
[data-testid="stSidebarNav"] {
    display: none;
}
</style>
""", unsafe_allow_html=True)
# -------------------------------
# SESSION STATE
# -------------------------------

if "favorites" not in st.session_state:
    st.session_state.favorites = []

if "history" not in st.session_state:
    st.session_state.history = []


 
# -------------------------------
# SIDEBAR
# -------------------------------

with st.sidebar:

    # HOME LENS AT THE TOP
    st.markdown("""
    <div style="padding: 20px 5px 20px 5px; text-align: center;">
        <h1 style="color:#17466D; font-size:30px; margin-bottom:8px;">
            🏡 Home Lens
        </h1>
        <p style="color:#52738E; font-size:14px;">
            Discover Homes. Know Their Value.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### Navigation")

    st.page_link("app.py", label="Home", icon="🏠")
    st.page_link("pages/1_Explore.py", label="Explore Properties", icon="🔎")
    st.page_link("pages/2_Predict.py", label="Predict Price", icon="🧮")
    st.page_link("pages/3_Compare.py", label="Compare Properties", icon="⚖️")
    st.page_link("pages/4_Market_Insights.py", label="Market Insights", icon="📊")
    st.page_link("pages/5_Favorites.py", label="Favourites", icon="❤️")
    st.page_link("pages/6_EMI_Calculator.py", label="EMI Calculator", icon="🧮")

    st.divider()

    st.caption("Powered by Machine Learning")

# -------------------------------
# HERO SECTION
# -------------------------------

st.markdown("""
<div class="hp-hero">
    <h1>Discover Your Dream Home.</h1>
    <h1 class="hp-highlight">Know Its Estimated Value.</h1>
    <p>
        Make smarter property decisions with intelligent
        house price predictions powered by Machine Learning.
    </p>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("### Find the right property value")
    st.write(
        "Explore properties, compare prices and estimate "
        "house values with our smart prediction system."
    )

    if st.button("✨ Predict House Price", use_container_width=True):
        st.switch_page("pages/2_Predict.py")

    if st.button("Explore Properties", use_container_width=True):
        st.switch_page("pages/1_Explore.py")

with col2:
    st.image(
        "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?w=1000",
        use_container_width=True
    )

st.write("")
st.divider()

# -------------------------------
# STATISTICS
# -------------------------------

st.markdown("## Your Property Insights")

c1, c2, c3, c4 = st.columns(4)

c1.metric("ML Model", "Linear Regression")
c2.metric("Technology", "Python")
c3.metric("Prediction", "Smart AI")
c4.metric("Experience", "Easy & Fast")

st.write("")
st.divider()

# -------------------------------
# FEATURED PROPERTIES
# -------------------------------

st.markdown("## Explore Property Categories")
st.caption("Discover different types of homes.")

p1, p2, p3 = st.columns(3)

with p1:
    st.markdown('<div class="hp-card">', unsafe_allow_html=True)
    st.image(
        "https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?w=700",
        use_container_width=True
    )
    st.markdown("### 🏠 Modern Apartments")
    st.write("Explore comfortable apartment properties.")
    st.markdown("</div>", unsafe_allow_html=True)

with p2:
    st.markdown('<div class="hp-card">', unsafe_allow_html=True)
    st.image(
        "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=700",
        use_container_width=True
    )
    st.markdown("### 🏡 Independent Houses")
    st.write("Discover spacious independent homes.")
    st.markdown("</div>", unsafe_allow_html=True)

with p3:
    st.markdown('<div class="hp-card">', unsafe_allow_html=True)
    st.image(
        "https://images.unsplash.com/photo-1600566753086-00f18fb6b3ea?w=700",
        use_container_width=True
    )
    st.markdown("### 🌆 Luxury Properties")
    st.write("Explore elegant modern living spaces.")
    st.markdown("</div>", unsafe_allow_html=True)

st.write("")
st.divider()

# -------------------------------
# HOW IT WORKS
# -------------------------------

st.markdown("## How HomePrice Works")

a, b, c = st.columns(3)

with a:
    st.markdown("### 01")
    st.markdown("**Enter Property Details**")
    st.write("Provide the area, location and other property features.")

with b:
    st.markdown("### 02")
    st.markdown("**Machine Learning Analysis**")
    st.write("Our trained Linear Regression model processes your inputs.")

with c:
    st.markdown("### 03")
    st.markdown("**Get Price Estimate**")
    st.write("View your estimated property price instantly.")

st.write("")
st.divider()

# -------------------------------
# EXTRA FEATURES
# -------------------------------

st.markdown("## More Tools for Smarter Decisions")

f1, f2, f3 = st.columns(3)

with f1:
    st.markdown("### 📊 Market Insights")
    st.write("Understand property price patterns through charts.")

with f2:
    st.markdown("### ⚖️ Property Comparison")
    st.write("Compare property features and estimated prices.")

with f3:
    st.markdown("### 🧮 EMI Calculator")
    st.write("Estimate monthly loan repayments.")

st.write("")
st.divider()

# -------------------------------
# FOOTER
# -------------------------------

st.markdown("""
<div class="hp-footer">
    <h3>🏡 HomePrice</h3>
    <p>Find Your Dream Home. Know Its Worth.</p>
    <p>Built with Python, Streamlit and Machine Learning.</p>
    <p>© 2026 HomePrice. All Rights Reserved.</p>
</div>
""", unsafe_allow_html=True)
