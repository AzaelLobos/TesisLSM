
from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base, SessionLocal
from schemas import FraseEntrada
from procesamiento.lector_movimientos import cargar_movimiento
import models

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Sistema de generación de señas LSM"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def inicio():
    return {"mensaje": "Backend de LSM funcionando"}

@app.get("/api/salud")
def comprobar_conexion():

    try:
        with engine.connect() as conexion:
            conexion.execute(text("SELECT 1"))

        return {
            "backend": "conectado",
            "base_datos": "conectada",
            "mensaje": "Conexion exitosa con PostgreSQL"
        }

    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail=f"Error de conexion: {str(error)}"
        )

@app.get("/api/movimientos/{nombre}")
def consultar_movimiento(nombre: str):

    try:
        # Cargar movimiento desde el archivo TXT
        movimiento = cargar_movimiento(nombre)

        # Obtener dimensiones
        frames = movimiento.shape[0]
        puntos = movimiento.shape[1]
        coordenadas = movimiento.shape[2]

        return {
            "mensaje": "Movimiento cargado correctamente",
            "movimiento": nombre.strip().lower(),
            "frames": frames,
            "puntos_por_frame": puntos,
            "coordenadas_por_punto": coordenadas,
            "forma": list(movimiento.shape),

            # Enviar todas las coordenadas a React
            "datos": movimiento.tolist()
        }

    except FileNotFoundError:
        raise HTTPException(
            status_code=404,
            detail=f"No se encontró el movimiento: {nombre}"
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


@app.post("/api/frases")
def guardar_frase(datos: FraseEntrada):

    db: Session = SessionLocal()

    try:
        nueva_frase = models.Frase(
            texto=datos.frase.strip()
        )

        if not nueva_frase.texto:
            raise HTTPException(
                status_code=400,
                detail="La frase no puede estar vacia"
            )

        db.add(nueva_frase)
        db.commit()
        db.refresh(nueva_frase)

        return {
            "mensaje": "Frase guardada correctamente",
            "id": nueva_frase.id,
            "frase": nueva_frase.texto,
            "fecha": nueva_frase.fecha.isoformat()
        }

    except HTTPException:
        raise

    except Exception as error:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail=f"No se pudo guardar la frase: {str(error)}"
        )

    finally:
        db.close()

@app.get("/api/frases")
def listar_frases():

    db: Session = SessionLocal()

    try:
        frases = (
            db.query(models.Frase)
            .order_by(models.Frase.id.desc())
            .all()
        )

        return [
            {
                "id": frase.id,
                "frase": frase.texto,
                "fecha": frase.fecha.isoformat()
            }
            for frase in frases
        ]

    finally:
        db.close()
