Agriculture Chatbot for Farmers
Backend API using FastAPI and Document Retrieval
Project Overview

Farmers often need quick and clear answers about crop diseases and government schemes. This project provides a backend chatbot that helps with both.

The system answers questions about:

Citrus plant diseases and treatments

Government agriculture schemes and support

Questions that involve both topics

The chatbot works by reading information from documents and returning relevant answers through an API.

What This Project Does

The system follows a simple flow:

Receives a question from the user

Identifies the intent of the question

Searches relevant documents

Returns a clear answer

The focus is on accuracy, reliability, and ease of use.

Key Features

Backend-only API built with FastAPI

Intent classification:

disease

scheme

hybrid

Document-based search using ChromaDB

PDF files used as the knowledge source

No paid APIs required

Stable and predictable behavior

How the System Works
User Question
   ↓
Intent Detection
   ↓
Select Relevant Documents
   ↓
Semantic Search
   ↓
Answer Returned as JSON

Project Structure
agri-chatbot-rag/
├── app/
│   ├── main.py              #( API entry point )
│   ├── intent_classifier.py #( Intent detection)
│   ├── rag_pipeline.py      #( Retrieval logic)
│   ├── vectorstore.py       #( Vector database handling)
│   ├── pdf_loader.py        #( PDF loading and chunking)
│   ├── schemas.py           #( Request and response models)
│   └── config.py            #( Configuration)
│
├── data/
│   ├── CitrusPlantPestsAndDiseases.pdf
│   └── GovernmentSchemes.pdf
│
├── chroma_db/               # Generated vector database
├── create_db.py             # Script to build the database
├── requirements.txt
└── README.md

Technologies Used

Python

FastAPI

LangChain (community modules)

ChromaDB

Sentence Transformers (HuggingFace)

PyPDF

Due to hackathon time constraints, routing logic is implemented deterministically. The architecture is compatible with LangChain Agents or LangGraph workflows and can be extended without structural changes.

Intent Detection

Intent detection is handled using a keyword-based approach.

This method works well because:

The domain is limited

Queries follow clear patterns

Results are consistent and explainable

Supported intents:

disease

scheme

hybrid

Knowledge Sources

The chatbot uses two document collections:

Citrus plant pests and diseases

Government agriculture schemes

Each document is:

Loaded from PDF

Split into chunks

Converted into embeddings

Stored in a vector database

LLM and API Usage Decision

This project does not depend on paid LLM APIs.

The decision was made to:

Avoid billing and quota issues

Keep the system easy to reproduce

Ensure stable behavior during evaluation

Use free, local embedding models

The design remains flexible and can support hosted LLMs later if needed.

How to Run the Project
Create a virtual environment
python -m venv venv

Activate the environment (Windows)
venv\Scripts\activate

Install dependencies
pip install -r requirements.txt

Build the vector database
python create_db.py

Start the server
python -m uvicorn app.main:app --reload

API Usage
Endpoint
POST /query

Example Request
{
  "question": "What government schemes can help manage citrus canker?"
}

Example Response
{
  "success": true,
  "intent": "hybrid",
  "answer": "..."
}

Notes

This project focuses only on backend functionality

Swagger UI behavior may vary on local systems

API logic works correctly when deployed

Future Improvements

Multi-language support

Frontend interface

Cloud deployment

Conversation history

Advanced intent classification

Final Notes

This project focuses on:

Clear design

Practical decisions

Cost efficiency

Explainable logic

It avoids unnecessary complexity while remaining easy to extend.