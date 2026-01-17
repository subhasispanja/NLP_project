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
        for i, sent in enumerate(sentences, start=1):

            st.write(f"{i}.{sent}")
    else:
        st.warning("Please enter some text to analyze.")