import altair as alt
import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="GharValue", page_icon="🏡", layout="wide")
st.markdown("""<style>
[data-testid="stMetric"]{background:#F3F9FF;border:1px solid #BFDFF7;border-radius:14px;padding:16px;border-top:5px solid #2F8FE0;box-shadow:0 6px 18px rgba(47,143,224,.15);transition:transform .2s}
[data-testid="stMetric"]:hover{transform:translateY(-4px)}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#D6ECFC,#FFFFFF)}
.hero{background:linear-gradient(120deg,#1E73C9,#6EC1F5);border-radius:20px;padding:30px;box-shadow:0 10px 26px rgba(30,115,201,.25);margin-bottom:18px}
.hero,.hero h2{color:#fff}
</style>""", unsafe_allow_html=True)

@st.cache_resource
def load_model():
    return joblib.load("model.pkl")

@st.cache_data
def load_data():
    return pd.read_csv("clean.csv")

saved, df = load_model(), load_data()
model = saved["model"]
history = st.session_state.setdefault("history", [])
places = sorted(df.location.unique())

st.markdown("""<style>
div[role="radiogroup"]{gap:8px;justify-content:center}
div[role="radiogroup"] label{background:#E8F4FD;padding:8px 18px;border-radius:30px}
.card{border:1px solid #CFE6F9;border-radius:18px;overflow:hidden;margin-bottom:16px;box-shadow:0 6px 16px rgba(47,143,224,.14)}
.top{background:linear-gradient(135deg,#BFE3FB,#EAF6FF);font-size:52px;text-align:center;padding:18px}
.body{padding:14px 18px}.price{color:#1E73C9;font-size:24px;font-weight:700}
</style>""", unsafe_allow_html=True)

PAGES = ["🏠 Home", "💰 Predict Price", "📊 Analytics", "🏘️ Explore", "🕘 History"]
st.markdown("## 🏡 GharValue")
page = st.radio("Menu", PAGES, horizontal=True, label_visibility="collapsed")

def hero(title, text):
    st.markdown(f'<div class="hero"><h2>{title}</h2>{text}</div>', unsafe_allow_html=True)

def money(lakh):
    return f"₹{lakh / 100:.2f} Cr" if lakh >= 100 else f"₹{lakh:.1f} L"

def go(name):
    st.session_state["Menu"] = name

places = sorted(df.location.unique())

if page == PAGES[0]:
    hero("Find the right price for your next home", "Price estimates and market insights for Bengaluru.")
    a, b, c = st.columns(3)
    a.metric("Total predictions", len(history))
    b.metric("Average predicted price", money(np.mean([h["price_lakh"] for h in history])) if history else "None yet")
    c.metric("Listings analysed", f"{len(df):,}")
    st.subheader("About the project")
    st.write(f"A Linear Regression model trained on Bengaluru listings. Test R²: {saved['metrics']['r2']:.3f}, "
             f"average error: {money(saved['metrics']['mae'])}.")
    a, b = st.columns(2)
    a.button("Predict a price", type="primary", on_click=go, args=(PAGES[1],), width='stretch')
    b.button("Explore properties", on_click=go, args=(PAGES[3],), width='stretch')

elif page == PAGES[1]:
    hero("Predict price", "Enter the property details.")
    with st.form("predict"):
        a, b = st.columns(2)
        place = a.selectbox("Locality", places)
        sqft = b.number_input("Area (sq ft)", 300, 10000, 1200, 50)
        bhk = a.slider("BHK", 1, 6, 2)
        bath = b.slider("Bathrooms", 1, 6, 2)
        submit = st.form_submit_button("Predict price", type="primary")
    if submit:
        row = {"location": place, "sqft": sqft, "bhk": bhk, "bath": bath}
        price = float(model.predict(pd.DataFrame([row]))[0])
        history.append({**row, "price_lakh": round(price, 1)})
        a, b = st.columns(2)
        a.metric("Estimated price", money(price))
        emi = price * 0.8 * 1e5 * (0.085 / 12) / (1 - (1 + 0.085 / 12) ** -240)
        b.metric("Estimated monthly EMI", f"₹{emi:,.0f}")
        st.caption("EMI assumes 20% down payment, 8.5% interest and 20 years.")

elif page == PAGES[2]:
    hero("Analytics", "Property price insights.")
    a, b = st.columns(2)
    a.subheader("Top 10 localities (median, lakh)")
    a.bar_chart(df[df.location != "Other"].groupby("location").price.median().nlargest(10),
                horizontal=True, color="#2F8FE0")
    b.subheader("Median price by BHK (lakh)")
    b.bar_chart(df[df.bhk <= 6].groupby("bhk").price.median(), color="#6EC1F5")
    st.subheader("Area vs price (lakh)")
    st.scatter_chart(df.sample(2000, random_state=1), x="sqft", y="price", color="#2F8FE0")

elif page == PAGES[3]:
    hero("Explore properties", "Sample listings from the dataset.")
    a, b, c = st.columns(3)
    place = a.selectbox("Locality", ["All"] + places)
    bhk = b.selectbox("BHK", ["All", 1, 2, 3, 4])
    budget = c.slider("Maximum price (lakh)", 20, 500, 150, 10)
    view = df[df.price <= budget]
    if place != "All":
        view = view[view.location == place]
    if bhk != "All":
        view = view[view.bhk == bhk]
    st.caption(f"{len(view):,} matching listings")
    if view.empty:
        st.info("No matches. Try a higher budget or another locality.")
    else:
        cols = st.columns(3)
        for i, r in enumerate(view.sample(min(9, len(view)), random_state=1).itertuples()):
            name = "Other locality" if r.location == "Other" else r.location
            cols[i % 3].markdown(f'<div class="card"><div class="top">🏠</div><div class="body">'
                f'<div class="price">{money(r.price)}</div><b>{name}</b><br>'
                f'{r.bhk:.0f} BHK · {r.bath:.0f} bath · {r.sqft:,.0f} sq ft</div></div>', unsafe_allow_html=True)

else:
    hero("Prediction history", "Predictions made in this session.")
    if history:
        table = pd.DataFrame(history)
        st.dataframe(table, hide_index=True, width='stretch')
        st.download_button("Download CSV", table.to_csv(index=False), "predictions.csv")
        st.button("Clear history", on_click=history.clear)
    else:
        st.info("No predictions yet.")