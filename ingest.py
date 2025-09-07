import fitz  # PyMuPDF
from sentence_transformers import SentenceTransformer
import chromadb
import os

# Persistent DB
client = chromadb.PersistentClient(path="db")
collection = client.get_or_create_collection("docs")

# Embedding model
embedder = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')

def ingest_pdf(pdf_path):
    print(f"[INFO] Ingesting {pdf_path}...")
    doc = fitz.open(pdf_path)
    text_chunks = []

    for page in doc:
        text = page.get_text().strip()
        for i in range(0, len(text), 1000):  # chunk size ~1000 chars
            chunk = text[i:i+1000]
            if chunk:
                text_chunks.append(chunk)

    print(f"[INFO] Creating embeddings for {len(text_chunks)} chunks...")
    embeddings = embedder.encode(text_chunks, show_progress_bar=True)

    for idx, (chunk, emb) in enumerate(zip(text_chunks, embeddings)):
        collection.add(
            ids=[f"{os.path.basename(pdf_path)}_{idx}"],
            embeddings=[emb.tolist()],
            documents=[chunk]
        )

    print("[INFO] PDF ingested successfully!")

if __name__ == "__main__":
    pdf_file = input("Enter PDF path: ")
    ingest_pdf(pdf_file)
