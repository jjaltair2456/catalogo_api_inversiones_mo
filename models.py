from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    description = Column(String, nullable=True)

    # Relación: Una categoría contiene muchos productos
    products = relationship("Product", back_populates="category")


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)

    # Textos diseñados para las ventas online
    sales_description = Column(String, nullable=False)
    price = Column(Float, nullable=False)

    # URL o enlace de los flyers de marketing
    flyer_url = Column(String, nullable=True)

    # Relación (Clave Foránea)
    category_id = Column(Integer, ForeignKey("categories.id"))

    # Relación bidireccional
    category = relationship("Category", back_populates="products")