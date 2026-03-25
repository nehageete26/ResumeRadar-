import streamlit as st
st.header("Resume-Radar")
st.text("According to your resume i.e your skills , experience , interests and projects you will be recommended with job opening with their apply link!")

from extractor import extract_text
uploaded_file = st.file_uploader("Upload your resume here")
if uploaded_file is not None:
    file_bytes = uploaded_file.read()
    resume_text = extract_text(file_bytes, uploaded_file.name)
    st.success("Resume extracted successfully!")
    st.text_area("Extracted Text", value=resume_text, height=300)


