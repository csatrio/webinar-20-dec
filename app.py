import streamlit as st
import os
import tempfile
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate

# Load environment variables
load_dotenv()

st.set_page_config(page_title="RAG Chatbot", page_icon="🤖")

st.title("🤖 RAG Chatbot with Private Knowledge Base")

# Initialize session state for chat history and vector store
if "messages" not in st.session_state:
    st.session_state.messages = []

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

# Sidebar for file upload
with st.sidebar:
    st.header("Data Ingestion")
    uploaded_file = st.file_uploader("Upload a PDF or Text file", type=["pdf", "txt"])
    
    if uploaded_file is not None:
        process_button = st.button("Process File")
        if process_button:
            with st.spinner("Processing..."):
                try:
                    # Save uploaded file typically to temp
                    with tempfile.NamedTemporaryFile(delete=False, suffix=f".{uploaded_file.name.split('.')[-1]}") as tmp_file:
                        tmp_file.write(uploaded_file.getvalue())
                        tmp_file_path = tmp_file.name

                    # Load data
                    if uploaded_file.name.endswith(".pdf"):
                        loader = PyPDFLoader(tmp_file_path)
                    else:
                        loader = TextLoader(tmp_file_path)
                    
                    docs = loader.load()
                    
                    # Split text
                    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
                    splits = text_splitter.split_documents(docs)
                    
                    # Create vector store
                    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
                    vector_store = FAISS.from_documents(
                        documents=splits, 
                        embedding=embeddings
                    )
                    
                    st.session_state.vector_store = vector_store
                    st.success(f"Processed {len(splits)} chunks!")
                    
                    # Cleanup
                    os.remove(tmp_file_path)
                    
                except Exception as e:
                    st.error(f"Error processing file: {e}")

# Chat interface
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask a question about your document"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate response
    with st.chat_message("assistant"):
        if st.session_state.vector_store is None:
            st.warning("Please upload and process a document first.")
            response_content = "Please upload and process a document first."
        else:
            try:
                retriever = st.session_state.vector_store.as_retriever()
                
                llm = ChatOpenAI(model="gpt-4o-mini")
                
                prompt_template = ChatPromptTemplate.from_template("""
                Answer the following question based only on the provided context:

                <context>
                {context}
                </context>

                Question: {input}
                """)
                
                document_chain = create_stuff_documents_chain(llm, prompt_template)
                retrieval_chain = create_retrieval_chain(retriever, document_chain)
                
                response = retrieval_chain.invoke({"input": prompt})
                response_content = response["answer"]
                
                st.markdown(response_content)
                
                # Optional: Show sources (expandable)
                with st.expander("View Source Documents"):
                    for i, doc in enumerate(response["context"]):
                        st.markdown(f"**Source {i+1}:**")
                        st.markdown(doc.page_content[:200] + "...")
                        
            except Exception as e:
                response_content = f"An error occurred: {e}"
                st.error(response_content)

    st.session_state.messages.append({"role": "assistant", "content": response_content})
