import streamlit as st
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
import nltk

# Download required data
nltk.download('stopwords')
nltk.download('punkt')

st.title("Stop Word Removal")

text = st.text_area("Enter your text")

if st.button("Remove Stopwords"):
    tokens = word_tokenize(text)

    stop_words = set(stopwords.words('english'))

    digits = '0123456789'
    stop_words.update(list(digits))

    filtered = [word for word in tokens if word.lower() not in stop_words]

    remove_count = len(tokens) - len(filtered)

    st.write("Filtered Text:")
    st.write(" ".join(filtered))

    st.write("Number of removed words:", remove_count)
