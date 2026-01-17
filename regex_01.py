import streamlit as st
import re

st.title("URL and Email Cleaner")

text = st.text_area("Enter text with email and URL")

remove_urls = st.checkbox("Remove URLs")
remove_emails = st.checkbox("Remove Emails")

if st.button("Clean Text"):
    result = text

    if remove_urls:
        result = re.sub(r'https?://\S+|www\.\S+', '', result)

    if remove_emails:
        result = re.sub(r'\S+@\S+', '', result)

    st.subheader("Cleaned Text")
    st.write(result)
