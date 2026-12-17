from app.services.embedding_service import generate_embeddings
from app.services.vector_store_service import VectorStore
from app.services.llm_service import generate_answer


VECTOR_DB_PATH = "vector_db"


class RAGService:

    def __init__(self):
        self.vector_store = VectorStore.load(
            VECTOR_DB_PATH
        )

    def ask(self, question):

        # Generate embedding for the user's question
        question_embedding = generate_embeddings(
            [question]
        )[0]

        # Retrieve relevant document chunks
        retrieved_chunks = self.vector_store.search(
            question_embedding,
            top_k=3
        )

        if not retrieved_chunks:
            return "No relevant information found in the document."

        # Combine retrieved chunks into context
        context = "\n\n".join(
            retrieved_chunks
        )

        # Generate answer using the LLM
        answer = generate_answer(
            question,
            context
        )

        return answer
