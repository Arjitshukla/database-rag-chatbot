from sqlalchemy import Column, Integer, String, Float, Text
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    category = Column(String)
    description = Column(Text)
    price = Column(Float)
    rating = Column(Float)
    stock = Column(Integer)


class KnowledgeBase(Base):
    __tablename__ = "knowledge_base"

    id = Column(Integer, primary_key=True)
    title = Column(Text)
    content = Column(Text)
    category = Column(Text)
    source = Column(Text)


class Review(Base):
    __tablename__ = "product_reviews"

    id = Column(Integer, primary_key=True)
    product_name = Column(Text)
    review = Column(Text)
    rating = Column(Integer)