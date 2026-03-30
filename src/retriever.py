from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings()

# Load vector DB
db = FAISS.load_local("vector_db", embedding, allow_dangerous_deserialization=True)

retriever = db.as_retriever(search_kwargs={"k": 3})

def get_relevant_docs(query):
    docs = retriever.invoke(query)
    return docs