from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.api.routes import chat, health
from app.core.config import settings
from app.services.vector_store import VectorStoreService


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Yeh tab chalta hai jab server START hota hai
    print("🚀 Starting RAG Chatbot API...")
    VectorStoreService.initialize()  # FAISS ek baar load hoga
    print("✅ Vector store loaded!")
    
    yield  # ← Yahan server chalta rehta hai
    
    # Yeh tab chalta hai jab server BAND hota hai
    print("🛑 Shutting down...")


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Hybrid RAG Chatbot using PostgreSQL + FAISS + Groq",
    lifespan=lifespan
)

# CORS — frontend (React etc.) se requests aane dega
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes register karna
app.include_router(health.router, prefix="/api/v1", tags=["Health"])
app.include_router(chat.router, prefix="/api/v1", tags=["Chat"])


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)