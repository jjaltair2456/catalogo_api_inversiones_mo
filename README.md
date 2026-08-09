# Catálogo y Promociones API REST - FastAPI

Una API RESTful diseñada para la gestión de inventario comercial y activos de marketing. Este proyecto demuestra el diseño e implementación de bases de datos relacionales (Uno a Muchos) utilizando Python y SQLite.

## 🚀 Tecnologías Utilizadas
* **Framework Backend:** FastAPI
* **Base de Datos:** SQLite (Local)
* **ORM:** SQLAlchemy
* **Validación de Datos:** Pydantic
* **Servidor ASGI:** Uvicorn

## ⚙️ Características Principales
* **Diseño Relacional:** Arquitectura de base de datos con claves foráneas (Foreign Keys) que vinculan Categorías con múltiples Productos.
* **Gestión de Activos Digitales:** Almacenamiento estructurado de descripciones de ventas y URLs de flyers de marketing digital.
* **Filtros de Búsqueda:** Endpoints optimizados con "Query Parameters" para filtrar productos por nombre de artículo o precio máximo.
* **Validación Estricta:** Uso de Pydantic para garantizar tipos de datos correctos (ej. Float para precios, validación de campos obligatorios vs. opcionales).

## 🛠️ Instalación y Uso Local

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/tu-usuario/catalogo-api-fastapi.git](https://github.com/tu-usuario/catalogo-api-fastapi.git)
   cd catalogo-api-fastapi