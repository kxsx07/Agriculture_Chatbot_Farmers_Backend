from app.vectorstore import load_vectorstore

DISEASE_COLLECTION = "disease"
SCHEME_COLLECTION = "scheme"

def generate_answer(question: str, intent: str) -> str:
    """
    Retrieve relevant context from the vector database
    and return a grounded response.
    """

    if intent == "disease":
        collection = DISEASE_COLLECTION
    elif intent == "scheme":
        collection = SCHEME_COLLECTION
    else:
        # hybrid intent: search both
        disease_store = load_vectorstore(DISEASE_COLLECTION)
        scheme_store = load_vectorstore(SCHEME_COLLECTION)

        disease_docs = disease_store.similarity_search(question, k=2)
        scheme_docs = scheme_store.similarity_search(question, k=2)

        docs = disease_docs + scheme_docs
        if not docs:
            return "Sorry, I could not find relevant information for your query."

        context = "\n".join(doc.page_content for doc in docs)
        return "Based on the available information:\n\n" + context

    vectorstore = load_vectorstore(collection)
    docs = vectorstore.similarity_search(question, k=3)

    if not docs:
        return "Sorry, I could not find relevant information for your query."

    context = "\n".join(doc.page_content for doc in docs)
    return "Based on the available information:\n\n" + context
