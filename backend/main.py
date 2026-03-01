from fastapi import FastAPI
from models import product
from database import session,engine
import database_models
app=FastAPI()
database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "welcome to my page"

products= [
    product(id=1, name="Phone", description="A smartphone", price=699.99, quantity=50),
    product(id=2, name="Laptop", description="A powerful laptop", price=999.99, quantity=30),
    product(id=3, name="Pen", description="A blue ink pen", price=1.99, quantity=100),
    product(id=4, name="Table", description="A wooden table", price=199.99, quantity=20),
]
def init_db() :
    db=session()
    count=db.query(database_models.product).count

    if count==0 :
        for product in products :
            db.add(database_models.product(**product.model_dump()))
        db.commit()

init_db()

@app.get("/products")
def get_all_products() :
    db=session()
    db.query()
    return products
@app.get("/product/{id}")
def get_product_by_id(id:int) :
    for product in products :
        if product.id==id:
            return product
    return "product not found"
@app.post("/product")
def add_product(product : product) :
    products.append(product)
    return product
@app.put("/product")
def update_product(id : int , product :product) :
    for i in range(len(products)) :
        if products[i].id==id :
            products[i]=product
            return "Product Updated Successfully"
    return "product not found"
@app.delete("/product")
def delete_product(id:int ) :
    for i in range(len(products)) :
        if products[i].id==id :
            del products[i]
            return "Product Deleted Successfully"
    return "Product not found"
        