from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
# Load data
loader = TextLoader("data/catalog.txt")
documents = loader.load()

# Split into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)
chunks = splitter.split_documents(documents)

print(f"Total chunks: {len(chunks)}")

# Create embeddings
embedding = HuggingFaceEmbeddings()

# Create vector DB
db = FAISS.from_documents(chunks, embedding)
db.save_local("vector_db")

print("Vector DB created successfully!")