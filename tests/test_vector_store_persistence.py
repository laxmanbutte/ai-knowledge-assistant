
from app.services.pdf_service import extract_text_from_pdf
from app.services.chunk_service import split_text_into_chunks
from app.services.embedding_service import generate_embeddings
from app.services.vector_store_service import VectorStore


pdf_path = "documents/rag_chatbot_sample_document.pdf"

print("Reading PDF...")
text = extract_text_from_pdf(pdf_path)

print("Splitting text...")
chunks = split_text_into_chunks(text)

print("Generating embeddings...")
embeddings = generate_embeddings(chunks)

print("Building vector store...")
vector_store = VectorStore(embeddings.shape[1])
vector_store.add_embeddings(embeddings, chunks)

print("Saving vector store...")
vector_store.save("vector_db")

print("\nLoading saved vector store...")
loaded_store = VectorStore.load("vector_db")

print("\nSearching saved vector store...")
query = "What is an embedding?"

query_embedding = generate_embeddings([query])[0]

results = loaded_store.search(query_embedding, top_k=3)

print("\nSearch Results:")
for i, result in enumerate(results, start=1):
    print(f"\nResult {i}:\n{result}")
