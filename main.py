import streamlit as st
import langchain_helper
st.title("Cafe Name Generator")

country=st.sidebar.selectbox("Pick a Country",("Indian","Mexican","Italian","Japanese","American","Portugese"))

if country:
    response=langchain_helper.generate_cafe_name(country)
    st.header(response)
