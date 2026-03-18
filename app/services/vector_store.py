from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from typing import Optional

from app.core.config import settings


class VectorStoreService:

    """FAISS load first time then -> fast retrieval for all requests"""

    _vectorstore = None   
    _retriever = None    

    @classmethod
    def initialize(cls):
        if cls._vectorstore is not None:
            return  # ← already loaded 

        print("📦 Loading embeddings model...")
        embeddings = HuggingFaceEmbeddings(
            model_name=settings.EMBEDDING_MODEL,
            model_kwargs={"device": "cpu"}
        )

        print("📂 Loading FAISS index...")
        cls._vectorstore = FAISS.load_local(
            settings.FAISS_INDEX_PATH,
            embeddings,
            allow_dangerous_deserialization=True
        )

        cls._retriever = cls._vectorstore.as_retriever(
            search_type="mmr",
            search_kwargs={
                "k": settings.RETRIEVER_K,
                "lambda_mult": settings.RETRIEVER_LAMBDA_MULT
            }
        )
        print("✅ FAISS loaded successfully!")

    @classmethod
    def get_retriever(cls):
        """Ensure that initialize() is called before this. Otherwise, it will raise an error."""
        if cls._retriever is None:
            raise RuntimeError("Vector store not initialized. Call initialize() first.")
        return cls._retriever

    @classmethod
    def is_loaded(cls) -> bool:
        """Health check  — loaded or not"""
        return cls._vectorstore is not None