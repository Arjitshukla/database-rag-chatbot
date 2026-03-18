import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sqlalchemy.orm import Session
from langchain.schema import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from app.core.database import engine
from app.core.config import settings
from app.models.db_models import Product, KnowledgeBase, Review


def load_documents() -> list[Document]:
    """DB se data lo, clean karo, Documents banao"""
    documents = []

    with Session(engine) as session:
        products = session.query(Product).all()
        kb_items = session.query(KnowledgeBase).all()
        reviews  = session.query(Review).all()

    # --- Products ---
    for r in products:
        if not r.name or not r.description:
            continue
        if r.price is None or r.price <= 0:
            continue
        if r.rating is None or not (0 <= r.rating <= 5):
            continue

        documents.append(Document(
            page_content=(
                f"Product Name: {r.name.strip().lower()}\n"
                f"Category: {r.category.strip().lower() if r.category else ''}\n"
                f"Description: {r.description.strip().lower()}\n"
                f"Price: {r.price}\n"
                f"Rating: {r.rating}\n"
                f"Stock: {r.stock}"
            ),
            metadata={"type": "product", "name": r.name}
        ))

    # --- Knowledge Base ---
    for k in kb_items:
        if not k.content or len(k.content) < 20:
            continue

        documents.append(Document(
            page_content=(
                f"Title: {k.title.strip().lower() if k.title else ''}\n"
                f"Content: {k.content.strip().lower()}\n"
                f"Category: {k.category.strip().lower() if k.category else ''}\n"
                f"Source: {k.source}"
            ),
            metadata={"type": "knowledge_base", "title": k.title}
        ))

    # --- Reviews ---
    for rev in reviews:
        if not rev.review:
            continue
        if rev.rating is None or not (1 <= rev.rating <= 5):
            continue

        documents.append(Document(
            page_content=(
                f"Product: {rev.product_name.strip().lower()}\n"
                f"Review: {rev.review.strip().lower()}\n"
                f"Rating: {rev.rating}"
            ),
            metadata={"type": "review", "product_name": rev.product_name}
        ))

    return documents


def build_and_save_index():
    print("📦 DB se documents load ho rahe hain...")
    documents = load_documents()
    print(f"✅ {len(documents)} clean documents mile")

    # Chunks banao
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=80,
        separators=["\n\n", "\n", ".", " "]
    )
    chunks = splitter.split_documents(documents)
    print(f"✂️  {len(chunks)} chunks bane")

    # Embeddings banao
    print("🔢 Embeddings ban rahi hain — thoda time lagega...")
    embeddings = HuggingFaceEmbeddings(
        model_name=settings.EMBEDDING_MODEL,
        model_kwargs={"device": "cpu"}
    )

    # FAISS index banao aur save karo
    vectorstore = FAISS.from_documents(chunks, embeddings)
    vectorstore.save_local(settings.FAISS_INDEX_PATH)
    print(f"💾 FAISS index save ho gaya '{settings.FAISS_INDEX_PATH}/' mein")
    print("🎉 Done! Ab API start kar sakte ho.")


if __name__ == "__main__":
    build_and_save_index()