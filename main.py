import os
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.llms import Ollama
from langchain.chains import RetrievalQA

def main():
    # 1. Load the provided text file
    print("Loading data...")
    loader = TextLoader("./speech.txt")
    documents = loader.load()

    # 2. Split the text into manageable chunks
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = text_splitter.split_documents(documents)

    # 3. Create Embeddings 
    print("Initializing Embeddings...")
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

    # 4. Store in ChromaDB 
    # using a local directory inside the container for persistence
    print("Creating Vector Store...")
    vector_store = Chroma.from_documents(
        documents=chunks, 
        embedding=embeddings,
        persist_directory="./chroma_db" 
    )

    # 5. Setup Ollama
    # base_url points to the 'ollama' service defined in docker-compose
    print("Initializing LLM...")
    llm = Ollama(model="mistral", base_url="http://ollama:11434")

    # 6. Create Retrieval Chain 
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vector_store.as_retriever()
    )

    # Interactive Loop
    print("\n=== AmbedkarGPT Ready ===")
    print("Ask a question based on the speech (or type 'exit' to quit):")
    
    while True:
        user_input = input("\nQuery: ")
        if user_input.lower() == 'exit':
            break
        
        try:
            response = qa_chain.invoke(user_input)
            print(f"Answer: {response['result']}")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()