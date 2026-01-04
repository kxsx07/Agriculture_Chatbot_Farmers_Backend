from fastapi import FastAPI
from app.schemas import QueryRequest, QueryResponse
from app.intent_classifier import classify_intent
from app.rag_pipeline import generate_answer

app = FastAPI(title="Agriculture Chatbot RAG API")

@app.post("/query", response_model=QueryResponse)
def query_bot(request: QueryRequest):
    intent = classify_intent(request.question)
    answer = generate_answer(request.question, intent)

    return {
        "success": True,
        "intent": intent,
        "answer": answer
    }
