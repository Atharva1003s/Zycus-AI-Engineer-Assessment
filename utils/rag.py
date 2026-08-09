from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from dotenv import load_dotenv

# Load API Key
load_dotenv()

# Create Embedding Model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load Saved FAISS Index
vector_store = FAISS.load_local(
    "faiss_index",
    embedding_model,
    allow_dangerous_deserialization=True
)


def search_knowledge_base(query, k=3):
    """
    Search the knowledge base and return the top matching documents.
    """

    results = vector_store.similarity_search(
        query=query,
        k=k
    )

    return results