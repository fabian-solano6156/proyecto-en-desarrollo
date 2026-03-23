from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, dtos, crud
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/practicas", response_model=dtos.PracticaResponse)
def create_practica(practica: dtos.PracticaCreate, db: Session = Depends(get_db)):
    if practica.tipo == "electronica":
        if not practica.componentes or not practica.conexiones:
            raise HTTPException(status_code=400, detail="faltan datos de electronica")

    if practica.tipo == "computacion":
        if not practica.pasos or not practica.comandos:
            raise HTTPException(status_code=400, detail="faltan pasos o comandos")

    return crud.crear_practica(db, practica)

@app.get("/practicas", response_model=list[dtos.PracticaResponse])
def get_practicas(db: Session = Depends(get_db)):
    return crud.get_practicas(db)

@app.get("/practicas/{practica_id}", response_model=dtos.PracticaResponse)
def get_practica(practica_id: int, db: Session = Depends(get_db)):
    practica = crud.find_practica(db, practica_id)
    if not practica:
        raise HTTPException(status_code=404, detail="no encontrada")
    return practica

@app.delete("/practicas/{practica_id}")
def delete_practica(practica_id: int, db: Session = Depends(get_db)):
    practica = crud.eliminar_practica(db, practica_id)
    if not practica:
        raise HTTPException(status_code=404, detail="no encontrada")
    return {"mensaje": "eliminada"}

@app.post("/practicas/{practica_id}/archivos", response_model=dtos.ArchivoResponse)
def subir_archivo(practica_id: int, archivo: dtos.ArchivoCreate, db: Session = Depends(get_db)):
    practica = crud.find_practica(db, practica_id)
    if not practica:
        raise HTTPException(status_code=404, detail="practica no encontrada")
    return crud.crear_archivo(db, practica_id, archivo)

@app.get("/practicas/{practica_id}/archivos", response_model=list[dtos.ArchivoResponse])
def get_archivos(practica_id: int, db: Session = Depends(get_db)):
    return crud.get_archivos(db, practica_id)

@app.put("/practicas/{practica_id}", response_model=dtos.PracticaResponse)
def actualizar_practica(practica_id: int, practica: dtos.PracticaCreate, db: Session = Depends(get_db)):
    
    if practica.tipo not in ["electronica", "computacion"]:
        raise HTTPException(status_code=400, detail="tipo invalido")

    if practica.tipo == "electronica":
        if not practica.componentes or not practica.conexiones:
            raise HTTPException(status_code=400, detail="faltan datos de electronica")

    if practica.tipo == "computacion":
        if not practica.pasos or not practica.comandos:
            raise HTTPException(status_code=400, detail="faltan pasos o comandos")

    practica_db = crud.actualizar_practica(db, practica_id, practica)

    if not practica_db:
        raise HTTPException(status_code=404, detail="no encontrada")

    return practica_db

@app.put("/archivos/{archivo_id}", response_model=dtos.ArchivoResponse)
def actualizar_archivo(archivo_id: int, archivo: dtos.ArchivoCreate, db: Session = Depends(get_db)):
    archivo_db = crud.actualizar_archivo(db, archivo_id, archivo)
    if not archivo_db:
        raise HTTPException(status_code=404, detail="archivo no encontrado")
    return archivo_db