import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Budget Tracker", layout="wide")

st.title("💰 Jakub's Professional Budget")
st.write("Welcome to your simple, automated tracker.")

# Menu for manual test
with st.expander("Add Test Transaction"):
    amount = st.number_input("Amount (HKD)", min_value=0)
    cat = st.selectbox("Category", ["Studio", "Travel", "Physio", "Income"])
    if st.button("Save"):
        st.success(f"Saved ${amount} for {cat}!")

# Sample Visuals
chart_data = pd.DataFrame({
    "Category": ["Studio", "Food", "Travel", "Income"],
    "HKD": [5000, 2000, 3000, 15000]
})
fig = px.bar(chart_data, x="Category", y="HKD", color="Category")
st.plotly_chart(fig)
