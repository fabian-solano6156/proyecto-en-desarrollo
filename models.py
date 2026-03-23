from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base

class Practica(Base):
    __tablename__ = "practicas"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String)
    tipo = Column(String)  
    objetivo = Column(String)
    descripcion = Column(String)

    # electronica
    componentes = Column(String)
    herramientas = Column(String)
    conexiones = Column(String)
    codigo_embebido = Column(String)

    # computacion
    aplicaciones = Column(String)
    dependencias = Column(String)
    pasos = Column(String)
    comandos = Column(String)
    despliegue = Column(String)

class Archivo(Base):
    __tablename__ = "archivos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String)
    ruta = Column(String)
    practica_id = Column(Integer, ForeignKey("practicas.id"))
