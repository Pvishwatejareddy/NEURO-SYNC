from embeddings import create_embeddings
from vector_store import search_vectors


def query_system(question):

    # convert question to embedding
    question_vector = create_embeddings([question])[0]

    # search similar chunks
    results = search_vectors(question_vector)

    return results