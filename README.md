# database-rag-chatbot
# 🤖 Hybrid RAG Chatbot API

A production-ready FastAPI backend for an ecommerce chatbot using **Hybrid RAG**:
- 🗄️ **SQL Filtering** — PostgreSQL structured queries (price, rating filters)
- 🔍 **Vector Search** — FAISS + HuggingFace embeddings (semantic similarity)
- 🧠 **LLM** — Groq (LLaMA 3.1 8B Instant)

---

## 📁 Folder Structure
```
rag-chatbot/
│
├── main.py                  # FastAPI app entry point
├── .env                     # Keys/secrets — never commit this
├── .env.example             # Template for .env
├── requirements.txt
├── README.md
│
├── app/
│   ├── api/
│   │   └── routes/
│   │       ├── chat.py      # POST /api/v1/chat
│   │       └── health.py    # GET  /api/v1/health
│   │
│   ├── core/
│   │   ├── config.py        # All settings in one place
│   │   └── database.py      # DB session management
│   │
│   ├── models/
│   │   └── db_models.py     # Product, KnowledgeBase, Review
│   │
│   ├── schemas/
│   │   └── chat_schema.py   # Request/Response format
│   │
│   └── services/
│       ├── rag_service.py   # Hybrid RAG pipeline logic
│       └── vector_store.py  # FAISS singleton
│
└── scripts/
    └── build_index.py       # Run once to build FAISS index
```

---

## ⚙️ Setup

### 1. Install Dependencies
```bash
git clone <your-repo>
cd rag-chatbot
pip install -r requirements.txt
```

### 2. Create `.env` File
```bash
cp .env.example .env
```

Only these 2 values are required:
```
DATABASE_URL=postgresql://username:password@localhost:5432/rag_chatbot_db
GROQ_API_KEY=gsk_your_key_here
```

### 3. Build FAISS Index — Run Once
```bash
python scripts/build_index.py
```

### 4. Start the API
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### 5. Open in Browser
```
http://localhost:8000/docs
```

---

## 📡 API Endpoints

### `POST /api/v1/chat`

Request:
```json
{
  "question": "Best products under 200 with rating above 4",
  "session_id": "user-123"
}
```

Response:
```json
{
  "answer": "Here are the matching products...",
  "session_id": "user-123",
  "sources_used": 9
}
```

### `GET /api/v1/health`

Response:
```json
{
  "status": "ok",
  "version": "1.0.0",
  "vector_store_loaded": true
}
```

---

## 🔄 How Hybrid RAG Works
```
User Question
     │
     ├── extract_filters()
     │        └── "under 200, above 4" → {max_price: 200, min_rating: 4}
     │
     ├── SQL Query (PostgreSQL)
     │        └── Filtered products from DB
     │
     ├── Vector Search (FAISS MMR)
     │        └── Semantically similar documents
     │
     ├── Context = SQL Results + Vector Results
     │
     └── Groq LLM → Final Answer
```


## ⚠️ Important Notes

- Always run `build_index.py` **before** starting the API
- If new data is added to DB — run `build_index.py` again
- Never commit `.env` to GitHub
- FAISS index is loaded **once at startup** — no per request overhead