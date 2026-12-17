
from app.services.pdf_service import extract_text_from_pdf

pdf_path = "documents/rag_chatbot_sample_document.pdf"

text = extract_text_from_pdf(pdf_path)

print("PDF TEXT EXTRACTION SUCCESSFUL")
print("--------------------------------")

print(text)

print("--------------------------------")
print("Total characters:", len(text))
