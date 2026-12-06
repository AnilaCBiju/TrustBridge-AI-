
from pathlib import Path

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

KNOWLEDGE_PATH = BASE_DIR / "knowledge_base" / "support_policies.txt"
VECTORSTORE_PATH = BASE_DIR / "vectorstore"

# Step 1: Load the knowledge base
print("Loading knowledge base...")

loader = TextLoader(
    str(KNOWLEDGE_PATH),
    encoding="utf-8"
)

documents = loader.load()

print("Documents loaded:", len(documents))

# Step 2: Split documents into chunks
print("\nSplitting documents into chunks...")

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100,
    add_start_index=True
)

chunks = text_splitter.split_documents(documents)

print("Total chunks:", len(chunks))

# Step 3: Initialize embedding model
print("\nLoading embedding model...")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    model_kwargs={"device": "cpu"},
    encode_kwargs={"normalize_embeddings": True}
)

# Step 4: Create vector database
print("\nCreating ChromaDB vector store...")

vectorstore = Chroma(
    collection_name="smartshop_support",
    embedding_function=embeddings,
    persist_directory=str(VECTORSTORE_PATH)
)

# Reset the demo collection to avoid duplicate chunks
vectorstore.reset_collection()

vectorstore.add_documents(chunks)

print("\nVector database created successfully!")
print("Vector database location:", VECTORSTORE_PATH)

# Step 5: Test semantic retrieval
query = "How can I get a refund?"

print("\nTest Query:", query)

results = vectorstore.similarity_search(query, k=3)

for i, result in enumerate(results, start=1):
    print(f"\nResult {i}:")
    print(result.page_content)
