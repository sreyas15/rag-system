# 🧠 Mini RAG System (LangChain + FAISS)

A lightweight **Retrieval-Augmented Generation (RAG)** system for accurate, fast, and deterministic document-based question answering.

---

## 🚀 Overview

This project implements a RAG pipeline that retrieves relevant information using semantic search and returns precise answers without hallucination.

Unlike traditional LLM-based QA, this system uses an **extractive approach** to ensure correctness and reliability.

---

## ⚙️ Features

* 🔍 Semantic search using FAISS
* 🧠 Hugging Face embeddings (MiniLM)
* ⚡ Fast and deterministic responses
* 🧹 Preprocessing for noisy inputs and punctuation
* 🔄 Multi-query handling (multiple questions at once)
* 🎯 Keyword-based ranking for accurate answer selection
* ❌ No hallucination (extractive QA instead of generative)

---

## 🧠 System Architecture

User Query
→ Text Preprocessing
→ Embedding (MiniLM)
→ FAISS Vector Search
→ Sentence Ranking
→ Final Answer (Exact Sentence Extraction)

---

## 🛠️ Tech Stack

* **Programming:** Python
* **ML/NLP:** Hugging Face, Transformers, Sentence Transformers
* **Vector DB:** FAISS
* **Framework:** LangChain
* **Libraries:** NumPy, Pandas

---

## 📂 Project Structure

```bash
rag-system/
│── main.py              # Core RAG pipeline
│── data.txt             # Sample knowledge base
│── requirements.txt     # Dependencies
│── README.md            # Project documentation
```

---

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/sreyas15/rag-system.git
cd rag-system
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the system

```bash
python main.py
```

---

## 💡 Example

### Input:

```text
What is CNN? What is RNN?
```

### Output:

```text
CNN (Convolutional Neural Network) is used for image processing tasks.

RNN (Recurrent Neural Network) is used for sequential data.
```

---

## 🔍 Key Design Decisions

* Replaced generative QA with **extractive QA** to eliminate hallucinations
* Implemented **custom ranking logic** for better accuracy
* Added preprocessing to handle **noisy and multi-part queries**
* Focused on **low-latency real-time performance**

---

## 📈 Future Improvements

* Streamlit UI for interactive interface
* Support for PDF and multi-document inputs
* Integration with real LLM APIs
* Deployment as REST API (FastAPI)

---

## 👨‍💻 Author

**Sreyas Sanil Kumar**
📧 [sreyas1508@gmail.com](mailto:sreyas1508@gmail.com)
🔗 GitHub: https://github.com/sreyas15

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!
