from app.services.llm_service import generate_answer


question = "What does RAG stand for?"

context = """
RAG stands for Retrieval-Augmented Generation.
It retrieves relevant information from documents
and uses that information to generate answers.
"""

answer = generate_answer(question, context)

print("\nQuestion:")
print(question)

print("\nAI Answer:")
print(answer)
