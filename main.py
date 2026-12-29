from fastapi import FastAPI
from fastapi import Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import session,engine
import database_models
from sqlalchemy.orm import Session
app = FastAPI()

database_models.Base.metadata.create_all(bind=engine)

app.add_middleware(
     CORSMiddleware,
     allow_origins=["http://localhost:3000"],
     allow_methods=["*"],
)
@app.get("/")


def greet():
    return "Welocome to Telusko Classes"

products = [
    Product(id=1,name="Phone",description="A budget Phone",price=9999,quantity=10),
    Product(id=2,name="Tablet",description="A good looking",price=10000,quantity=12),
    Product(id=3,name="Table",description="A nice rich one",price=999.99,quantity=11)
    ]

def init_db():
    db=session()
    count=db.query(database_models.Product).count()
    print("Existing products:",count)
    if count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
        db.commit()
        print("products inserted successfully")
init_db()

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()
@app.get("/products")


def get_all_products(db:Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/products/{id}")

def get_product_by_id(id:int,db:Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        return db_product
    return "product is not found"

@app.post("/products")
def add_product(product: Product,db:Session = Depends(get_db)):

    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")
def update_product(id:int,product: Product,db:Session = Depends(get_db)):
        db_product = db.query(database_models.Product).filter(database_models.Product.id==id).first()
        if db_product:
            db_product.name=product.name
            db_product.description=product.description
            db_product.price=product.price
            db_product.quantity=product.quantity
            db.commit()
            return "product updated"
        else:
            return "product is not found"

@app.delete("/products/{id}")
def delete_product(id:int,db:Session = Depends(get_db)):
        db_product = db.query(database_models.Product).filter(database_models.Product.id==id).first()
        if db_product:
             db.delete(db_product)
             db.commit()
        else:
            return "products not found"