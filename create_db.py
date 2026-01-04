from app.pdf_loader import load_and_chunk_pdf
from app.vectorstore import create_vectorstore
from app.config import DISEASE_COLLECTION, SCHEME_COLLECTION

# Load and chunk PDFs
disease_docs = load_and_chunk_pdf("data/CitrusPlantPestsAndDiseases.pdf")
scheme_docs = load_and_chunk_pdf("data/GovernmentSchemes.pdf")

# Create vector databases
create_vectorstore(disease_docs, DISEASE_COLLECTION)
create_vectorstore(scheme_docs, SCHEME_COLLECTION)

print("✅ Vector database created successfully")
