from sklearn.feature_extraction.text import TfidfVectorizer 
corpus = ["text one", "text two", "text three"] 
vector = TfidfVectorizer() 
X = vector.fit_transform(corpus) 
print(vector.get_feature_names_out())
print(X.toarray()) 