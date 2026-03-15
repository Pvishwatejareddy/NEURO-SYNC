import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# in-memory storage
stored_chunks = []
stored_vectors = []


def store_vectors(chunks, vectors):

    global stored_chunks, stored_vectors

    for i in range(len(chunks)):
        stored_chunks.append(chunks[i])
        stored_vectors.append(vectors[i])


def search_vectors(query_vector, top_k=3):

    similarities = cosine_similarity([query_vector], stored_vectors)[0]

    top_indices = np.argsort(similarities)[::-1][:top_k]

    results = []

    for idx in top_indices:
        results.append(stored_chunks[idx])

    return results