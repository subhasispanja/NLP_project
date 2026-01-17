from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd

corpus = [
    "cats are cute and fluffy",
    "dogs are loyal and friendly",
    "cats and dogs can be friends"
]

vectorizer = TfidfVectorizer(lowercase=True, stop_words='english')
X = vectorizer.fit_transform(corpus)
df = pd.DataFrame(X.toarray(), columns=vectorizer.get_feature_names_out())

for i, row in df.iterrows():
    print(f"Document {i+1} TF-IDF Scores:")
    print(row[row > 0])
    print()