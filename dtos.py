from pydantic import BaseModel

class PracticaCreate(BaseModel):
    titulo: str
    tipo: str
    objetivo: str
    descripcion: str

    # electronica
    componentes: str | None = None
    herramientas: str | None = None
    conexiones: str | None = None
    codigo_embebido: str | None = None

    # computacion
    aplicaciones: str | None = None
    dependencias: str | None = None
    pasos: str | None = None
    comandos: str | None = None
    despliegue: str | None = None

class PracticaResponse(PracticaCreate):
    id: int

class ArchivoCreate(BaseModel):
    nombre: str
    ruta: str

class ArchivoResponse(ArchivoCreate):
    id: int
    practica_id: int
