from fastapi import FastAPI,Depends,HTTPException
from app.models.books import Book
from app.services import services
from app.schemas import schemas
from db import get_db, engine
from sqlalchemy.orm import Session

app = FastAPI()

@app.get("/books/",response_model=list[schemas.Book])
async def get_all_books(db:Session=Depends(get_db)):
    return services.get_books(db)

@app.get("/books/{id}",response_model=schemas.Book)
def get_book_by_id(id:int,db:Session=Depends(get_db)):
    book_queryset =services.get_book(db,id)
    if book_queryset:
        return book_queryset
    raise HTTPException(status_code=404,detail="Invalid book id")    

@app.post("/books/",response_model=schemas.Book)
def create_new_book(book:schemas.BookCreate,db:Session=Depends(get_db)):
    return services.create_book(db,book)

@app.put("/books/{id}",response_model=schemas.Book)
def update_book(book:schemas.BookCreate,id:int,db:Session=Depends(get_db)):
    db_update = services.update_book(db,book,id)
    if not db_update:
        raise HTTPException(status_code =404,detail="Book not found")
    return db_update    

@app.delete("/books/{id}",response_model=schemas.Book)
def delete_book(id:int,db:Session=Depends(get_db)):
    delete_entry = services.delete_book(db,id)
    if delete_entry:
        return delete_entry
    raise HTTPException(status_code =404,detail="Book not found")
from db import create_table
create_table()

#------Customer--------
@app.get("/customers/")
def get_all_customers(db: Session = Depends(get_db)):
    return services.get_customers(db)

@app.post("/customers/")
def add_customer(customer: schemas.CustomerCreate, db: Session = Depends(get_db)):
    return services.create_customer(db, customer)


@app.post("/customers/{customer_id}/buy/{book_id}", response_model=schemas.Customer)
def customer_buy_book(customer_id: int, book_id: int, db: Session = Depends(get_db)):
    customer = services.buy_book(db, customer_id, book_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer or Book not found")
    return customer

@app.get("/customers/{id}/books", response_model=list[schemas.Book])
def get_books_of_customer(id: int, db: Session = Depends(get_db)):
    return services.get_customer_books(db, id)

@app.get("/books/{id}/customers", response_model=list[schemas.Customer])
def get_customers_of_book(id: int, db: Session = Depends(get_db)):
    return services.get_book_customers(db, id)