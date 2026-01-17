import streamlit as st
from nltk.tokenize import sent_tokenize, word_tokenize as words_tokenize
st.title("text tokenizer app")
text = st.text_area("Enter your text:")
if st.button("analyze"):
    if text.strip():
        sentences = sent_tokenize(text)
        words = words_tokenize(text)

        st.write("### Results")
        st.write("Sentence count : ",len(sentences))
        st.write("First Word : ",words[0] if words else "N/A")
        st.write("Last Word : ",words[-1] if words else "N/A")

        st.write("### Sentences")
        for i,sent in  enumerate(sentences,start=1):
            st.write(f"{i}.{sent}")
    else:
        st.warning("Please enter some text to analyze.")
import streamlit as st
import string
import re
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import nltk

# download once
nltk.download('punkt')
nltk.download('stopwords')

st.title("🧹 Clean My Text")

text = st.text_area("Enter your text here:")

lower = st.checkbox("Convert to lowercase")
remove_punct = st.checkbox("Remove punctuation")
remove_num = st.checkbox("Remove numbers")
remove_stop = st.checkbox("Remove stopwords")

if st.button("Clean Text"):
    result = text

    if lower:
        result = result.lower()

    if remove_punct:
        result = ''.join([ch for ch in result if ch not in string.punctuation])

    if remove_num:
        result = ''.join([ch for ch in result if not ch.isdigit()])

    if remove_stop:
        words = word_tokenize(result)
        result = ' '.join(
            [word for word in words if word not in stopwords.words('english')]
        )

    st.subheader("✅ Cleaned Text:")
    st.write(result)