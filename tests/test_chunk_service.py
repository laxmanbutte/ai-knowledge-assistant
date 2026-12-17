
from app.services.pdf_service import extract_text_from_pdf
from app.services.chunk_service import split_text_into_chunks

pdf_path = "documents/rag_chatbot_sample_document.pdf"

text = extract_text_from_pdf(pdf_path)

chunks = split_text_into_chunks(
    text,
    chunk_size=500,
    overlap=100
)

print("CHUNKING SUCCESSFUL")
print("-------------------")

print("Total characters:", len(text))
print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks):

    print(f"\nChunk {i + 1}")
    print("-" * 30)
    print(chunk)
