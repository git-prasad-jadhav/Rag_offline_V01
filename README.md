# 🧠 Offline RAG-based PDF Question Answering System (Ollama + Llama.cpp)
This project is an offline-ready **Retrieval-Augmented Generation (RAG)** pipeline to **read any PDF** and **answer questions from it locally**, using **Mistral-7B**.

## 📋 Requirements
- Python 3.9+
- At least 8–12 GB RAM
- AVX2-compatible CPU (for llama.cpp)
- Streamlit

## 📦 Setup

```bash
pip install -r requirements.txt
```

## 📥 Model Download if dont want to use Ollama App
Manually download the model:

- [mistral-7b-instruct-v0.1.Q4_0.gguf](https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.1-GGUF)

Place it in the `models/` folder.

rename it with - mistral-7b-instruct.gguf


## 📥 App Download

Install Ollama:
👉 https://ollama.com/download

Pull Mistral model using Ollama cmd:
ollama pull mistral:instruct

Supports:
- ✅ Ollama (GPU-accelerated, easy install)
- ✅ llama-cpp-python (100% offline CPU-based fallback)
- ✅ Streamlit Web UI
- ✅ FAISS vector database
- ✅ No LangChain dependency

---

## 📁 Project Structure

```bash
Rag_offline_V01/
├── models/                 # Store your .gguf models here
├── app.py                  # Streamlit web app
├── chunk_text.py           # Chunks large text for retrieval
├── embed_store.py          # Embeds chunks & saves to FAISS
├── pdf_loader.py           # Extracts text from uploaded PDF
├── llm_runner.py           # Ollama-based LLM runner (default)
├── llm_runner_offline.py   # Offline fallback using llama-cpp-python
├── retrieve_answer.py      # Retrieves relevant chunks from FAISS
├── requirements.txt        # Required Python packages


## 🚀 Run the App

```bash
streamlit run app.py
```

Then open: http://localhost:8501/


🌐 How It Works
Upload a PDF
Text is extracted and chunked
Embeddings are created and stored in FAISS
When you ask a question:
It finds the top relevant chunks
Feeds them + question to the LLM
Returns the answer

🧩 Tech Stack
Streamlit – for the web UI
FAISS – for vector search
SentenceTransformers – to embed text
Ollama or llama-cpp-python – to run Mistral LLM locally
PyMuPDF – to extract PDF text

🙌 Contributing
PRs are welcome! Suggestions, bug fixes, and new features (multi-PDF, streaming answers, etc.) are appreciated.