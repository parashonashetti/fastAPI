from pydantic import BaseModel

class ProductDTO(BaseModel):
    id: int
    name: str
    price: int = 0
    contity: int = 0
    
