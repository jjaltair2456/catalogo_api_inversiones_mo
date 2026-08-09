from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional

import models
import schemas
from database import engine, get_db

# Crear las tablas en la base de datos local SQLite
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="API de Catálogo y Promociones", version="1.0.0")


# --- RUTAS DE CATEGORÍAS ---

@app.post("/categories/", response_model=schemas.CategoryResponse, status_code=201)
def create_category(category: schemas.CategoryCreate, db: Session = Depends(get_db)):
    db_category = db.query(models.Category).filter(models.Category.name == category.name).first()
    if db_category:
        raise HTTPException(status_code=400, detail="Esta categoría ya existe")

    new_category = models.Category(**category.model_dump())
    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    return new_category


@app.get("/categories/", response_model=List[schemas.CategoryResponse])
def get_categories(db: Session = Depends(get_db)):
    # Al consultar las categorías, SQLAlchemy traerá los productos asociados automáticamente
    return db.query(models.Category).all()


# --- RUTAS DE PRODUCTOS ---

@app.post("/products/", response_model=schemas.ProductResponse, status_code=201)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    # 1. Verificar de que la categoría a la que intentan asignar el producto realmente exista
    db_category = db.query(models.Category).filter(models.Category.id == product.category_id).first()
    if not db_category:
        raise HTTPException(status_code=404, detail="La categoría especificada no existe")

    # 2. Crear y guardar el producto
    new_product = models.Product(**product.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product


@app.get("/products/", response_model=List[schemas.ProductResponse])
def get_products(
        db: Session = Depends(get_db),
        max_price: Optional[float] = None,
        search: Optional[str] = None
):
    query = db.query(models.Product)

    # Aplicar filtros si el usuario los envía en la URL
    if max_price is not None:
        query = query.filter(models.Product.price <= max_price)
    if search is not None:
        query = query.filter(models.Product.name.contains(search))

    return query.all()