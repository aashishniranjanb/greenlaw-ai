"""
GreenLaw RAG Ingestion Pipeline
================================
Production-grade document ingestion for environmental law RAG.

This script:
1. Reads PDF law documents from backend/data/laws/
2. Extracts and chunks text with controlled overlap
3. Generates embeddings using sentence-transformers
4. Stores in FAISS vector index with metadata

Run: python backend/services/rag_ingest.py
"""

import os
import pickle
import faiss
import numpy as np
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer

# Paths
DATA_DIR = "backend/data/laws"
VECTOR_DIR = "backend/data/vector_store"

# Model for embeddings
model = SentenceTransformer("all-MiniLM-L6-v2")


def extract_chunks(text: str, chunk_size: int = 500, overlap: int = 100) -> list[str]:
    """
    Extract overlapping chunks from text.
    
    Controlled chunking is critical for legal documents:
    - chunk_size: Maximum characters per chunk
    - overlap: Characters shared between consecutive chunks
    
    This prevents cutting off legal clauses mid-sentence.
    """
    chunks = []
    start = 0
    
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()
        
        if chunk:  # Only add non-empty chunks
            chunks.append(chunk)
        
        start += chunk_size - overlap
    
    return chunks


def ingest_laws():
    """
    Main ingestion function.
    
    Reads all PDFs, chunks them, generates embeddings,
    and stores in FAISS index with metadata for traceability.
    """
    documents = []
    metadata = []
    
    print("📂 Scanning law documents...")
    
    law_files = [f for f in os.listdir(DATA_DIR) if f.endswith((".pdf", ".txt"))]
    
    if not law_files:
        print("⚠️ No law files found in backend/data/laws/")
        print("   Please add law PDFs or TXT files before running ingestion.")
        return
    
    for file in law_files:
        print(f"   Processing: {file}")
        
        try:
            file_path = os.path.join(DATA_DIR, file)
            
            if file.endswith(".pdf"):
                reader = PdfReader(file_path)
                full_text = " ".join(
                    page.extract_text() or "" for page in reader.pages
                )
            else:  # .txt file
                with open(file_path, "r", encoding="utf-8") as f:
                    full_text = f.read()
            
            # Clean text
            full_text = " ".join(full_text.split())
            
            chunks = extract_chunks(full_text)
            
            for i, chunk in enumerate(chunks):
                documents.append(chunk)
                metadata.append({
                    "source": file,
                    "chunk_id": i,
                    "total_chunks": len(chunks)
                })
            
            print(f"      → {len(chunks)} chunks extracted")
            
        except Exception as e:
            print(f"   ❌ Error processing {file}: {e}")
    
    if not documents:
        print("❌ No documents were successfully processed.")
        return
    
    print(f"\n🔢 Generating embeddings for {len(documents)} chunks...")
    embeddings = model.encode(documents, show_progress_bar=True)
    embeddings = np.array(embeddings).astype('float32')
    
    # Create FAISS index
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)
    
    # Save everything
    os.makedirs(VECTOR_DIR, exist_ok=True)
    
    faiss.write_index(index, f"{VECTOR_DIR}/laws.index")
    print(f"   ✅ FAISS index saved: {VECTOR_DIR}/laws.index")
    
    with open(f"{VECTOR_DIR}/documents.pkl", "wb") as f:
        pickle.dump(documents, f)
    print(f"   ✅ Documents saved: {VECTOR_DIR}/documents.pkl")
    
    with open(f"{VECTOR_DIR}/metadata.pkl", "wb") as f:
        pickle.dump(metadata, f)
    print(f"   ✅ Metadata saved: {VECTOR_DIR}/metadata.pkl")
    
    print(f"\n✅ Law documents ingested successfully!")
    print(f"   Total chunks: {len(documents)}")
    print(f"   Vector dimension: {dimension}")


if __name__ == "__main__":
    ingest_laws()
