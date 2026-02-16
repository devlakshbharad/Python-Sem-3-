#python -m streamlit run demo1.py -------for run this file


import streamlit as st
st.title("python")
st.header("this is header")
st.subheader("this is sub header")
st.write("this is work like print in python")
na=st.text_input("enter the name")
age=st.number_input("enter the age in number",min_value=18)
#slide bar
st.slider.title("this is slide bar")