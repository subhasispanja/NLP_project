import streamlit as st
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import nltk
import spacy
from nltk.stem import PorterStemmer

# Download required NLTK data
nltk.download('punkt')

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

st.title("🍕 Root Word Cloud Generator")

text = st.text_area("Enter your text:")
method = st.radio("Choose method:", ["Stemming", "Lemmatization"])

if text:
    words = nltk.word_tokenize(text)

    if method == "Stemming":
        ps = PorterStemmer()
        processed_words = [ps.stem(word) for word in words if word.isalpha()]

    else:  # Lemmatization
        doc = nlp(text)
        processed_words = [token.lemma_ for token in doc if token.is_alpha]

    processed_text = " ".join(processed_words)

    wc = WordCloud(
        width=800,
        height=400,
        background_color="white"
    ).generate(processed_text)

    fig, ax = plt.subplots()
    ax.imshow(wc, interpolation="bilinear")
    ax.axis("off")

    st.pyplot(fig)