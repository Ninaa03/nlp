from langchain_community.vectorstores import FAISS

from rag.embedder import embedding_model

from rag.loader import load_text

def create_vectorstore():

    chunks = load_text(
        "datasets/grammar.txt"
    )

    vectorstore = FAISS.from_texts(
        chunks,
        embedding_model
    )

    vectorstore.save_local(
        "vectorstore/faiss_index"
    )

    return vectorstore

def load_vectorstore():

    vectorstore = FAISS.load_local(
        "vectorstore/faiss_index",
        embedding_model,
        allow_dangerous_deserialization=True
    )

    return vectorstore