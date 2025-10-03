from sqlalchemy import Column, Integer, String
from sqlalchemy.sql import func
from db import Base
from sqlalchemy.orm import relationship
from app.models.customer import customer_books

class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String, index=True)
    author = Column(String,index=True)
    year = Column(Integer)
    customers = relationship(
        "Customer",
        secondary=customer_books,
        back_populates="books"
    )