import streamlit as st
st.set_page_config(page_title="Simple Calculator")
st.title("Simple Calculator")
st.write("Perform basic arithmetic operations.")

# User Inputs
num1 = st.number_input("Enter the First Number", value=0.0)
num2 = st.number_input("Enter the Second Number", value=0.0)

# Calculate Button
if st.button("Calculate"):
    result=num1+num2
    st.success(f"Result: {result}")