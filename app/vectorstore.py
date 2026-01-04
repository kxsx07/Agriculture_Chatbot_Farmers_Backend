from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

# Free local embedding model
embedding = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

def create_vectorstore(docs, collection_name):
    return Chroma.from_documents(
        documents=docs,
        embedding=embedding,
        collection_name=collection_name,
        persist_directory="chroma_db"
    )

def load_vectorstore(collection_name):
    return Chroma(
        collection_name=collection_name,
        embedding_function=embedding,
        persist_directory="chroma_db"
    )
