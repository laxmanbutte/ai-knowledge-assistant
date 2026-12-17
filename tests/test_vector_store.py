
from app.services.pdf_service import extract_text_from_pdf
from app.services.chunk_service import split_text_into_chunks
from app.services.embedding_service import generate_embeddings
from app.vector_store import VectorStore


pdf_path = "documents/rag_chatbot_sample_document.pdf"

print("Reading PDF...")
text = extract_text_from_pdf(pdf_path)

print("Splitting text into chunks...")
chunks = split_text_into_chunks(text)

print("Generating embeddings...")
embeddings = generate_embeddings(chunks)

print("Creating FAISS vector store...")
vector_store = VectorStore(embedding_dimension=embeddings.shape[1])

vector_store.add_embeddings(embeddings, chunks)

print("Searching for relevant chunks...")
query = "What is Retrieval Augmented Generation?"

query_embedding = generate_embeddings([query])[0]

results = vector_store.search(query_embedding, top_k=3)

print("\nSearch Results:")
for i, result in enumerate(results, start=1):
    print(f"\nResult {i}:\n{result}")

