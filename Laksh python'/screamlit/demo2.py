import streamlit as st
import time
st.header("welcome")
if st.button:
    progress=st.progress(0)
    for i in range(100):
        with st.spinner("prcessing"):
         
         time.sleep(0.03)
         progress.progress(i+1)
    st.info("task complete")
