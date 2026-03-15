from sklearn.feature_extraction.text import TfidfVectorizer

vectorizer = TfidfVectorizer()

def create_embeddings(chunks):

    vectors = vectorizer.fit_transform(chunks)

    return vectors.toarray()