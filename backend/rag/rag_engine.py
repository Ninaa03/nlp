from rag.vector_store import load_vectorstore

vectorstore = load_vectorstore()

def retrieve_context(query):

    docs = vectorstore.similarity_search(
        query,
        k=2
    )

    context = ""

    for doc in docs:

        context += doc.page_content + "\n"

    return context