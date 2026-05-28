from langchain_community.vectorstores import FAISS
from app.embeddings.embedding_model import get_embeddings
from app.utils.constants import FAISS_PATH

def create_index(documents):
    embeddings = get_embeddings()
    db = FAISS.from_documents(documents, embeddings)
    db.save_local(FAISS_PATH)
    return db

def load_index():
    embeddings = get_embeddings()
    return FAISS.load_local(
        FAISS_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )