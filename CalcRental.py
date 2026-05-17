# app.py
import streamlit as st

st.set_page_config(page_title="Rental Real Estate Calculator", layout="wide")

st.title("Rental Real Estate Calculator")

def calculate_monthly_mortgage(principal, annual_interest, loan_years):
    monthly_rate = (annual_interest / 100) / 12
    total_payments = loan_years * 12

    if monthly_rate == 0:
        return principal / total_payments

    mortgage = principal * (
        monthly_rate / (1 - (1 + monthly_rate) ** (-total_payments))
    )
    return mortgage

col1, col2 = st.columns([1, 2])

with col1:
    house_price = st.slider("House Price", 200000, 2000000, 500000, 10000)
    monthly_rent = st.slider("Monthly Rent", 1000, 10000, 3000, 100)
    down_payment = st.slider("Down Payment", 40000, 400000, 100000, 5000)
    loan_years = st.slider("Loan Term in Years", 1, 30, 30)
    annual_interest = st.slider("Annual Interest", 0.0, 10.0, 5.0, 0.1)
    monthly_taxes = st.slider("Monthly Taxes", 0, 1000, 250, 10)

principal = house_price - down_payment
down_payment_percent = (down_payment / house_price) * 100
monthly_rent_to_value = (monthly_rent / house_price) * 100
annual_gross_rental = monthly_rent * 12
monthly_mortgage = calculate_monthly_mortgage(
    principal, annual_interest, loan_years
)
annual_profit = annual_gross_rental - ((monthly_mortgage + monthly_taxes) * 12)

with col2:
    st.header("Rental Real Estate Calculator")

    st.write(f"**House Price:** ${house_price:,.0f}")
    st.write(
        f"**Down Payment ({down_payment_percent:.0f}%):** ${down_payment:,.0f}"
    )
    st.write(f"**Principle:** ${principal:,.0f}")
    st.write(f"**Monthly Mortgage:** ${monthly_mortgage:,.0f}")
    st.write(f"**Monthly Rent-To-Value:** {monthly_rent_to_value:.2f}%")
    st.write(f"**Annual Gross Rental:** ${annual_gross_rental:,.0f}")
    st.write(f"**Annual Profit:** ${annual_profit:,.0f}")