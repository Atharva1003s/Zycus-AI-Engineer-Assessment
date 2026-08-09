from langchain_community.document_loaders import DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Path to Knowledge Base
KB_PATH = "knowledge-base"

# Load all Markdown files
loader = DirectoryLoader(
    KB_PATH,
    glob="**/*.md"
)

documents = loader.load()

print(f"Loaded {len(documents)} documents.")

# Split documents into smaller chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = text_splitter.split_documents(documents)

print(f"Created {len(chunks)} chunks.")

# Create Embedding Model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Build FAISS Vector Database
vector_store = FAISS.from_documents(
    chunks,
    embedding_model
)

# Save locally
vector_store.save_local("faiss_index")

print("Vector Database Created Successfully!")