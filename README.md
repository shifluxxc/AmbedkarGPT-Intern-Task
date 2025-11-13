# AmbedkarGPT-Intern-Task
AmbedkarGPT is a command-line Q&A application that allows users to ask questions about a specific speech by Dr. B.R. Ambedkar. It leverages a Retrieval-Augmented Generation (RAG) pipeline to ensure answers are based solely on the provided text.
The project is built entirely with open-source, local-first tools: * LLM: Ollama (Mistral 7B) * Framework: LangChain * Vector Database: ChromaDB * Embeddings: HuggingFace all-MiniLM-L6-v2 .This system runs 100% offline, requiring no API keys or internet access after setup.## 🛠️ Tech Stack

* **Orchestration:** LangChain 
* **LLM:** Ollama with Mistral 7B
* **Vector Database:** ChromaDB 
* **Embeddings:** HuggingFace `sentence-transformers/all-MiniLM-L6-v2` 
* **Containerization:** Docker & Docker Compose
* **Language:** Python 

## How to Run

You must have **Docker** and **Docker Compose** installed on your system to run this project.

### 1. Clone the Repository

```bash
git clone [https://github.com/YOUR_USERNAME/AmbedkarGPT-Intern-Task.git](https://github.com/YOUR_USERNAME/AmbedkarGPT-Intern-Task.git)
cd AmbedkarGPT-Intern-Task
docker-compose up -d --build
docker exec -it ollama_engine ollama pull mistral
docker exec -it ambedkar_gpt python main.py
```

