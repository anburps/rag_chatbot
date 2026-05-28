from app.chunking.splitter import get_splitter
from app.vectordb.faiss_store import create_index

def index_docs(documents):
    splitter = get_splitter()
    chunks = splitter.split_documents(documents)
    return create_index(chunks)