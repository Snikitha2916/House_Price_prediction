
import streamlit as st

st.set_page_config(
    page_title="EMI Calculator | HomePrice",
    page_icon="🧮",
    layout="wide"
)

st.title("🧮 Home Loan EMI Calculator")
st.write("Calculate your estimated monthly home loan payment.")
st.divider()

st.markdown("### Enter Loan Details")

col1, col2 = st.columns(2)

with col1:
    loan_amount = st.number_input(
        "Loan Amount (₹)",
        min_value=100000,
        max_value=100000000,
        value=3000000,
        step=100000
    )

    interest_rate = st.number_input(
        "Annual Interest Rate (%)",
        min_value=0.1,
        max_value=30.0,
        value=8.5,
        step=0.1
    )

with col2:
    years = st.slider(
        "Loan Duration (Years)",
        min_value=1,
        max_value=30,
        value=20
    )

    down_payment = st.number_input(
        "Down Payment (₹)",
        min_value=0,
        max_value=100000000,
        value=500000,
        step=100000
    )

# EMI calculation
if st.button("Calculate EMI", use_container_width=True):

    if down_payment >= loan_amount:
        st.error("Down payment must be less than the property loan amount.")

    else:
        principal = loan_amount - down_payment
        monthly_rate = interest_rate / (12 * 100)
        months = years * 12

        if monthly_rate == 0:
            emi = principal / months
        else:
            emi = (
                principal
                * monthly_rate
                * (1 + monthly_rate) ** months
                / ((1 + monthly_rate) ** months - 1)
            )

        total_payment = emi * months
        total_interest = total_payment - principal

        st.success("Your EMI calculation is ready!")

        c1, c2, c3 = st.columns(3)

        c1.metric("Monthly EMI", f"₹{emi:,.2f}")
        c2.metric("Total Interest", f"₹{total_interest:,.2f}")
        c3.metric("Total Payment", f"₹{total_payment:,.2f}")

        st.info(
            f"Loan Principal: ₹{principal:,.2f}"
        )

st.divider()

st.caption(
    "HomePrice | EMI is an estimate and excludes additional "
    "bank charges, fees and insurance."
)
