from app.models.books import Book
from sqlalchemy.orm import Session
from app.schemas.schemas import BookCreate, CustomerCreate 
from app.models.customer import Customer


def create_book(db:Session,data:BookCreate):
    book_instance=Book(**data.model_dump())
    db.add(book_instance)
    db.commit()
    db.refresh(book_instance)
    return book_instance

def get_books(db:Session):
    return db.query(Book).all() 

def get_book(db:Session,book_id:int):
    return db.query(Book).filter(Book.id==book_id).first()     

def update_book(db:Session,book:BookCreate,book_id:int):
    book_queryset=db.query(Book).filter(Book.id==book_id).first()
    if book_queryset:
        for key,value in book.model_dump().items():
            setattr(book_queryset,key,value)
        db.commit()
        db.refresh(book_queryset )
    return book_queryset     

def delete_book(db:Session,id:int):
    book_queryset=db.query(Book).filter(Book.id==id).first()
    if book_queryset:
        db.delete(book_queryset)
        db.commit()
    return book_queryset    

#Customer
def get_customers(db: Session):
    return db.query(Customer).all()

def create_customer(db: Session, customer: CustomerCreate):
    db_customer = Customer(**customer.dict())
    db.add(db_customer)
    db.commit()
    db.refresh(db_customer)
    return db_customer



# Link customer with a book (buy action)
def buy_book(db: Session, customer_id: int, book_id: int):
    customer = db.query(Customer).filter(Customer.id == customer_id).first()
    book = db.query(Book).filter(Book.id == book_id).first()
    if customer and book:
        customer.books.append(book)
        db.commit()
        db.refresh(customer)
        return customer
    return None

# Get all books of a customer
def get_customer_books(db: Session, customer_id: int):
    customer = db.query(Customer).filter(Customer.id == customer_id).first()
    return customer.books if customer else []

# Get all customers who bought a book
def get_book_customers(db: Session, book_id: int):
    book = db.query(Book).filter(Book.id == book_id).first()
    return book.customers if book else []
    