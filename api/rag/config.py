import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class Settings:
    DOCS_PATH = os.path.join(BASE_DIR, "documents")
    DB_PATH = os.path.join(BASE_DIR, "vectorstore", "db_faiss")
    CHUNK_SIZE = 512
    CHUNK_OVERLAP = 64
    TOP_K = 3  
    EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
    LLM_REPO_ID = "google/flan-t5-base"
    HF_TOKEN = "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"

settings = Settings()
    