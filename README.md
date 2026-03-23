# API de Gestión de Prácticas

Este proyecto es una API backend construida con **FastAPI** y **SQLAlchemy** para gestionar prácticas académicas de las áreas de Electrónica y Computación. El sistema permite crear, listar, consultar y eliminar prácticas, además de asociar archivos a las mismas.

## Características

- **Gestión de Prácticas**: CRUD completo para prácticas.
- **Validación por Tipo**:
  - *Electrónica*: Valida la existencia de componentes y conexiones.
  - *Computación*: Valida la existencia de pasos y comandos.
- **Archivos**: Capacidad para registrar archivos asociados a una práctica.
- **Base de Datos**: Utiliza SQLite por defecto para facilitar el desarrollo.

## Requisitos Previos

- Python 3.7 o superior.

## Instalación

1. **Descargar el código**: Asegúrate de tener todos los archivos del proyecto en una carpeta (`main.py`, `models.py`, `dtos.py`, `crud.py`, `database.py`).

2. **Crear un entorno virtual** (Recomendado para aislar las dependencias):
   ```bash
   python -m venv venv
   ```

3. **Activar el entorno virtual**:
   - En Windows:
     ```bash
     .\venv\Scripts\activate
     ```
   - En macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Instalar dependencias**:
   Ejecuta el siguiente comando para instalar las librerías necesarias (`fastapi`, `uvicorn`, `sqlalchemy`):
   ```bash
   pip install fastapi uvicorn sqlalchemy
   ```

## Ejecución del Proyecto

Para iniciar el servidor de desarrollo, ejecuta el siguiente comando desde la carpeta raíz del proyecto:

```bash
uvicorn main:app --reload
```

Si todo es correcto, verás un mensaje indicando que el servidor está corriendo en `http://127.0.0.1:8000`.

> **Nota**: Al iniciar la aplicación por primera vez, se creará automáticamente el archivo de base de datos `practicas.db` en el mismo directorio.

## Documentación Interactiva

FastAPI genera documentación automática para probar los endpoints. Una vez iniciado el servidor, abre tu navegador en:

- **Swagger UI**: http://127.0.0.1:8000/docs
  - Aquí podrás probar interactivamente los métodos GET, POST, DELETE, etc.
- **ReDoc**: http://127.0.0.1:8000/redoc
  - Documentación alternativa en formato lectura.

- Crear práctica
POST http://127.0.0.1:8000/practicas
Body (JSON) en raw:
{
  "titulo": "control motor",
  "tipo": "electronica",
  "objetivo": "controlar velocidad",
  "descripcion": "uso de pwm",
  "componentes": "arduino, motor",
  "conexiones": "pin 9",
  "codigo_embebido": "analogWrite(9, 128);"
}

- Obtener todas las prácticas
GET http://127.0.0.1:8000/practicas

- Obtener práctica por ID
GET http://127.0.0.1:8000/practicas/{id}

- Eliminar práctica
DELETE http://127.0.0.1:8000/practicas/{id}

- Subir archivo a práctica
POST http://127.0.0.1:8000/practicas/{id}/archivos

Obtener archivos de una práctica
GET http://127.0.0.1:8000/practicas/{id}/archivos

editar practica
PUT http://127.0.0.1:8000/practicas/{id}

editar archivo 
PUT http://127.0.0.1:8000/archivos/1