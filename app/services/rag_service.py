import re
from sqlalchemy.orm import Session
from langchain_groq import ChatGroq

from app.core.config import settings
from app.models.db_models import Product
from app.services.vector_store import VectorStoreService


def extract_filters(question: str) -> dict:
    filters = {}

    price_match = re.search(r"under (\d+)", question.lower())
    if price_match:
        filters["max_price"] = int(price_match.group(1))

    rating_match = re.search(r"(above|greater than) (\d+(?:\.\d+)?)", question.lower())
    if rating_match:
        filters["min_rating"] = float(rating_match.group(2))

    return filters


def fetch_filtered_products(db: Session, filters: dict) -> list:
    query = db.query(Product)

    if "max_price" in filters:
        query = query.filter(Product.price <= filters["max_price"])

    if "min_rating" in filters:
        query = query.filter(Product.rating > filters["min_rating"])

    return query.limit(20).all()


def build_hybrid_context(question: str, db: Session) -> tuple[str, int]:
    filters = extract_filters(question)
    context_parts = []

    sql_products = fetch_filtered_products(db, filters)
    for r in sql_products:
        context_parts.append(
            f"Product Name: {r.name}\n"
            f"Category: {r.category}\n"
            f"Description: {r.description}\n"
            f"Price: {r.price}\n"
            f"Rating: {r.rating}\n"
            f"Stock: {r.stock}\n"
        )

    retriever = VectorStoreService.get_retriever()
    vector_docs = retriever.invoke(question)
    for doc in vector_docs:
        context_parts.append(doc.page_content)

    context = "\n\n---\n\n".join(context_parts)
    return context, len(context_parts)


def get_chat_response(question: str, db: Session) -> tuple[str, int]:
    context, sources_count = build_hybrid_context(question, db)

    prompt = f"""You are a strict ecommerce assistant.

ONLY use the provided context to answer. DO NOT make up anything.

RULES:
- Only include products that EXACTLY match the filters.
- If rating must be above 4, then 4.0 is NOT allowed.
- If no products found, clearly say so.

Context:
{context}

Question:
{question}

Answer clearly with only the correct filtered products."""

    llm = ChatGroq(
        model_name=settings.GROQ_MODEL,
        temperature=settings.GROQ_TEMPERATURE,
        api_key=settings.GROQ_API_KEY
    )

    response = llm.invoke(prompt)
    return response.content, sources_count

