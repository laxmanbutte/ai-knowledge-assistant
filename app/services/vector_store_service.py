
import faiss
import numpy as np
import json
import os


class VectorStore:
    def __init__(self, embedding_dimension: int):
        self.index = faiss.IndexFlatL2(embedding_dimension)
        self.text_chunks = []

    def add_embeddings(self, embeddings, text_chunks):
        embeddings = np.array(
            embeddings,
            dtype="float32"
        )

        self.index.add(embeddings)
        self.text_chunks.extend(text_chunks)

    def search(self, query_embedding, top_k: int = 3):
        query_embedding = np.array(
            [query_embedding],
            dtype="float32"
        )

        top_k = min(top_k, self.index.ntotal)

        if top_k == 0:
            return []

        distances, indices = self.index.search(
            query_embedding,
            top_k
        )

        results = []

        for index in indices[0]:
            if index != -1:
                results.append(self.text_chunks[index])

        return results

    def save(self, folder_path: str):
        os.makedirs(folder_path, exist_ok=True)

        faiss.write_index(
            self.index,
            os.path.join(folder_path, "vector.index")
        )

        with open(
            os.path.join(folder_path, "chunks.json"),
            "w",
            encoding="utf-8"
        ) as file:
            json.dump(self.text_chunks, file, ensure_ascii=False)

        print("Vector store saved successfully!")

    @classmethod
    def load(cls, folder_path: str):
        index_path = os.path.join(folder_path, "vector.index")
        chunks_path = os.path.join(folder_path, "chunks.json")

        index = faiss.read_index(index_path)

        with open(
            chunks_path,
            "r",
            encoding="utf-8"
        ) as file:
            text_chunks = json.load(file)

        vector_store = cls(index.d)
        vector_store.index = index
        vector_store.text_chunks = text_chunks

        print("Vector store loaded successfully!")

        return vector_store
