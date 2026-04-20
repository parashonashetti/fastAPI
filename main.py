from fastapi import FastAPI
from mockdata import products
app = FastAPI()

@app.get ("/")
def home():
   return "this is my first fastapi program welcome"

@app.get("/products")
def get_products():
    return products

# path parameter 
@app.get("/products/{product_id}")
def get_product_id(product_id:int):
    
    
 for OneProduct in products:
    if OneProduct.get("id") == product_id:
        return OneProduct

 return {
                    "error":"id not found"
        }
 
#  querry parameters

@app.get("/greet")
def greeting(name:str, age:int ):
    return{
        "name":f"hellow {name}, your age is {age} right ?"
    }