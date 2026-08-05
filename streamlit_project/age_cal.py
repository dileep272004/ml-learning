import streamlit as st
from datetime import date

# Title
st.title("🎂 Age Calculator Dashboard")

# User Input
name = st.text_input("Enter Your Name")

birth_date = st.date_input(
    "Select Your Date of Birth",
    min_value=date(1900, 1, 1),
    max_value=date.today()
)

# Calculate age
today = date.today()

age = today.year - birth_date.year

# Check if birthday has occurred this year
if (today.month, today.day) < (birth_date.month, birth_date.day):
    age -= 1

# Display Result
if st.button("Calculate Age"):
    st.success(f"Hello, {name}!")
    st.write(f"**Date of Birth:** {birth_date.strftime('%d-%m-%Y')}")
    st.write(f"**Current Age:** 🎉 {age} years")