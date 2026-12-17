from app.services.rag_service import RAGService


rag = RAGService()

question = "What is FAISS responsible for?"

answer = rag.ask(question)

print("\nQuestion:")
print(question)

print("\nRAG Answer:")
print(answer)
