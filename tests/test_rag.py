import os
import shutil
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

print("Starting test...")
load_dotenv()

# Create dummy file
with open("dummy.txt", "w") as f:
    f.write("Antigravity is a powerful AI agent. It uses advanced coding capabilities to assist users.")

try:
    print("Loading data...")
    loader = TextLoader("dummy.txt")
    docs = loader.load()
    
    print("Splitting text...")
    splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=0)
    splits = splitter.split_documents(docs)
    
    print("Creating vector store...")
    embeddings = OpenAIEmbeddings()
    # FAISS does not need a persist directory for in-memory usage
    db = FAISS.from_documents(splits, embeddings)
    
    print("Testing retrieval...")
    retriever = db.as_retriever()
    results = retriever.invoke("What is Antigravity?")
    
    if results:
        print(f"SUCCESS: Retrieved {len(results)} documents.")
        print(f"Top result: {results[0].page_content}")
    else:
        print("FAILURE: No results found.")

except Exception as e:
    print(f"ERROR: {e}")

finally:
    # Cleanup
    if os.path.exists("dummy.txt"):
        os.remove("dummy.txt")
