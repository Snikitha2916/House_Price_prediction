
import streamlit as st

st.set_page_config(
    page_title="EMI Calculator | HomePrice",
    page_icon="🧮",
    layout="wide"
)

st.title("🧮 Home Loan EMI Calculator")
st.write("Plan your home loan with an easy EMI calculator.")

st.divider()

col1, col2 = st.columns(2)

with col1:
    loan_amount = st.number_input(
        "Property / Loan Amount (₹)",
        min_value=100000,
        value=3000000,
        step=100000
    )

    down_payment = st.number_input(
        "Down Payment (₹)",
        min_value=0,
        value=500000,
        step=100000
    )

with col2:
    interest = st.number_input(
        "Annual Interest Rate (%)",
        min_value=0.1,
        value=8.5,
        step=0.1
    )

    years = st.slider(
        "Loan Duration",
        1, 30, 20
    )

if st.button("Calculate Monthly EMI", use_container_width=True):

    if down_payment >= loan_amount:
        st.error("Down payment must be less than the property amount.")

    else:
        principal = loan_amount - down_payment
        months = years * 12
        rate = interest / 1200

        if rate == 0:
            emi = principal / months
        else:
            emi = (
                principal * rate * (1 + rate) ** months
                / ((1 + rate) ** months - 1)
            )

        total = emi * months
        interest_amount = total - principal

        st.success("EMI calculated successfully!")

        a, b, c = st.columns(3)

        a.metric("Monthly EMI", f"₹{emi:,.2f}")
        b.metric("Total Interest", f"₹{interest_amount:,.2f}")
        c.metric("Total Payment", f"₹{total:,.2f}")

        st.write("### Payment Breakdown")

        st.progress(
            min(1.0, principal / total),
            text="Principal repayment"
        )

        st.progress(
            min(1.0, interest_amount / total),
            text="Interest payment"
        )

st.caption("HomePrice | EMI estimates exclude additional bank charges.")
