from pydantic import BaseModel
from typing import List, Optional

class BookBase(BaseModel):
    title:str
    author:str
    description:str
    year:int

class BookCreate(BookBase):
    pass
class Book(BookBase):
    id:int
    class Config:
        #orm_mode =True
        from_attributes =True
# ---------------- Customer ----------------
class CustomerBase(BaseModel):
    name: str
    email: str
    phone: str | None = None

class CustomerCreate(CustomerBase):
    pass

class Customer(CustomerBase):
    id: int
    books: List[Book] = []
    class Config:
        from_attributes = True