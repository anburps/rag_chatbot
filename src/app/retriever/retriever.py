from app.vectordb.faiss_store import load_index

def get_retriever():
    db = load_index()
    data = db.as_retriever(search_kwargs={"k": 1})
    if not data:
        raise ValueError("No data found")
    return data

