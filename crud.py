from sqlalchemy.orm import Session
import models, dtos

def get_practicas(db: Session):
    return db.query(models.Practica).all()

def find_practica(db: Session, practica_id: int):
    return db.query(models.Practica).filter(models.Practica.id == practica_id).first()

def crear_practica(db: Session, practica: dtos.PracticaCreate):
    db_practica = models.Practica(**practica.dict())
    db.add(db_practica)
    db.commit()
    db.refresh(db_practica)
    return db_practica

def eliminar_practica(db: Session, practica_id: int):
    db_practica = find_practica(db, practica_id)
    if db_practica:
        db.delete(db_practica)
        db.commit()
    return db_practica

def crear_archivo(db: Session, practica_id: int, archivo: dtos.ArchivoCreate):
    db_archivo = models.Archivo(**archivo.dict(), practica_id=practica_id)
    db.add(db_archivo)
    db.commit()
    db.refresh(db_archivo)
    return db_archivo

def get_archivos(db: Session, practica_id: int):
    return db.query(models.Archivo).filter(models.Archivo.practica_id == practica_id).all()

def actualizar_practica(db: Session, practica_id: int, practica_update: dtos.PracticaCreate):
    db_practica = find_practica(db, practica_id)
    
    if db_practica:
        db_practica.titulo = practica_update.titulo
        db_practica.tipo = practica_update.tipo
        db_practica.objetivo = practica_update.objetivo
        db_practica.descripcion = practica_update.descripcion

        # electronica
        db_practica.componentes = practica_update.componentes
        db_practica.herramientas = practica_update.herramientas
        db_practica.conexiones = practica_update.conexiones
        db_practica.codigo_embebido = practica_update.codigo_embebido

        # computacion
        db_practica.aplicaciones = practica_update.aplicaciones
        db_practica.dependencias = practica_update.dependencias
        db_practica.pasos = practica_update.pasos
        db_practica.comandos = practica_update.comandos
        db_practica.despliegue = practica_update.despliegue

        db.commit()
        db.refresh(db_practica)
        return db_practica

def actualizar_archivo(db: Session, archivo_id: int, archivo_update: dtos.ArchivoCreate):
    db_archivo = db.query(models.Archivo).filter(models.Archivo.id == archivo_id).first()
    
    if db_archivo:
        db_archivo.nombre = archivo_update.nombre
        db_archivo.ruta = archivo_update.ruta
        db.commit()
        db.refresh(db_archivo)
        return db_archivo