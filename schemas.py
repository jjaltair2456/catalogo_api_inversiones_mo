from pydantic import BaseModel
from typing import List, Optional

# --- Esquemas de Producto ---
class ProductBase(BaseModel):
    name: str
    sales_description: str
    price: float
    flyer_url: Optional[str] = None
    category_id: int

class ProductCreate(ProductBase):
    pass

class ProductResponse(ProductBase):
    id: int

    class Config:
        from_attributes = True

# --- Esquemas de Categoría ---
class CategoryBase(BaseModel):
    name: str
    description: Optional[str] = None

class CategoryCreate(CategoryBase):
    pass

class CategoryResponse(CategoryBase):
    id: int
    # ¡Magia relacional! Al consultar una categoría, nos traerá todos sus productos
    products: List[ProductResponse] = []

    class Config:
        from_attributes = True