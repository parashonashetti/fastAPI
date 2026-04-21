from fastapi import FastAPI
from mockdata import products
from dtos import ProductDTO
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
    
    
    
    
#different tupes of http methods 


#post method 

@app.post("/create_product")
def create_product(product_data:ProductDTO):
    product_data = product_data.model_dump()
    products.append(product_data)
    return {
        "status":" product created successfully", "data":products
        }
    
#update the data 
@app.put("/update_data/{product_id}")  
def update_products(product_data:ProductDTO, product_id:int):
    for index, oneproduct in enumerate(products):
        if oneproduct.get("id") == product_id:
            products[index] = product_data.model_dump()
    return{
        "status":"product update successfully", "product":product_data
        
    }
    
    return {
                    "error":"id not found"
        }
    
# delete the data
@app.delete("/delet/{product_id}")
def delete_product(product_id:int):
    for index, oneproduct in enumerate(products):
        if oneproduct.get("id") == product_id:
            deleted_product = products.pop(index)
    return{
        "status":"product deleted successfully", "product":deleted_product 
    
}
 
    


