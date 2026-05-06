from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from config import settings

def get_context(query):
    embeddings = HuggingFaceEmbeddings(model_name=settings.EMBEDDING_MODEL)
    db = FAISS.load_local(settings.DB_PATH, embeddings, allow_dangerous_deserialization=True)
    docs = db.similarity_search(query, k=settings.TOP_K)
    return "\n---\n".join([d.page_content for d in docs]), docs