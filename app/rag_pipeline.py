from langchain_openai import ChatOpenAI
from app.vectorstore import load_vectorstore
from app.config import DISEASE_COLLECTION, SCHEME_COLLECTION

llm = ChatOpenAI(temperature=0)

def retrieve_context(query, intent):
    contexts = []

    if intent in ["disease", "hybrid"]:
        disease_store = load_vectorstore(DISEASE_COLLECTION)
        contexts += disease_store.similarity_search(query, k=4)

    if intent in ["scheme", "hybrid"]:
        scheme_store = load_vectorstore(SCHEME_COLLECTION)
        contexts += scheme_store.similarity_search(query, k=4)

    return "\n".join([doc.page_content for doc in contexts])

def generate_answer(query, intent):
    context = retrieve_context(query, intent)

    if not context:
        return "Sorry, I could not find relevant information for your query."

    prompt = f"""
You are an agriculture assistant helping farmers.

Context:
{context}

Question:
{query}

Provide a clear, farmer-friendly answer.
"""

    response = llm.invoke(prompt)
    return response.content
