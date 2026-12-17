from app.services.pdf_service import extract_text_from_pdf
from app.services.chunk_service import split_text_into_chunks
from app.services.embedding_service import generate_embeddings

pdf_path = "documents/rag_chatbot_sample_document.pdf"

# Step 1: Extract text from PDF
text = extract_text_from_pdf(pdf_path)

# Step 2: Split text into chunks
chunks = split_text_into_chunks(
    text,
    chunk_size=500,
    overlap=100
)

# Step 3: Generate embeddings
embeddings = generate_embeddings(chunks)

# Step 4: Display results
print("EMBEDDING GENERATION SUCCESSFUL")
print("--------------------------------")
print("Total chunks:", len(chunks))
print("Embedding shape:", embeddings.shape)
print("First embedding:")
print(embeddings[0])