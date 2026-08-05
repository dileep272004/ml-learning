import streamlit as st

# Title
st.title("My First Streamlit App")

# User Inputs
name = st.text_input("Enter your name")
age = st.number_input("Enter your age", min_value=1, max_value=120, step=1)

# Button
if st.button("Submit"):
    st.success(f"Hello {name}!")
    st.write(f"Your age is {age} years.")