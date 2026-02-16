import streamlit as st
col1,col2=st.columns([1,2])
with col1:
    st.header("collo1")
with col2:
    st.success("with col2")
with st.expander("show movies name"):
    st.write("shadow of sin")
    st.write("Let Her be")
    st.write("LB~3")

