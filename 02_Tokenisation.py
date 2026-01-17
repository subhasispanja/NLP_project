import nltk
from nltk.tokenize import word_tokenize,sent_tokenize

text = "I am Aditya. I am your GenAI😂 trainer 😊"

tokens = word_tokenize(text)
print(tokens)
print(len(tokens))
print(sent_tokenize(text))

# nltk works on small dataset
# spacy is used for large dataset


import spacy

nlp = spacy.load("en_core_web_sm")
doc = nlp("I am Aditya. I am your GenAI😂 trainer 😊")

tokens_text = [token.text for token in doc]
tokens_obj = [token for token in doc]

print(tokens_text)
print(tokens_obj)
