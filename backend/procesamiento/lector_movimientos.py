from pathlib import Path
import numpy as np


# --------------------------------------------------
# Configuración
# --------------------------------------------------

PUNTOS_POR_FRAME = 21
COORDENADAS_POR_PUNTO = 3


# --------------------------------------------------
# Obtener ruta del movimiento
# --------------------------------------------------

def obtener_ruta_movimiento(nombre: str) -> Path:

    nombre = nombre.strip().lower()

    if not nombre:
        raise ValueError(
            "El nombre del movimiento no puede estar vacío."
        )

    if not nombre.endswith(".txt"):
        nombre += ".txt"

    ruta = (
        Path(__file__).resolve().parent.parent
        / "movimientos"
        / nombre
    )

    return ruta


# --------------------------------------------------
# Cargar movimiento
# --------------------------------------------------

def cargar_movimiento(nombre: str) -> np.ndarray:

    ruta = obtener_ruta_movimiento(nombre)

    if not ruta.exists():
        raise FileNotFoundError(
            f"No se encontró el archivo de movimiento: {ruta}"
        )

    datos = np.loadtxt(ruta)

    if datos.ndim != 2:
        raise ValueError(
            f"El archivo debe contener una matriz. "
            f"Forma encontrada: {datos.shape}"
        )

    if datos.shape[1] != COORDENADAS_POR_PUNTO:
        raise ValueError(
            f"Se esperaban {COORDENADAS_POR_PUNTO} "
            f"coordenadas por punto, "
            f"pero se encontraron {datos.shape[1]}."
        )

    total_puntos = datos.shape[0]

    if total_puntos % PUNTOS_POR_FRAME != 0:
        raise ValueError(
            f"La cantidad de puntos ({total_puntos}) "
            f"no es divisible entre {PUNTOS_POR_FRAME}."
        )

    frames = total_puntos // PUNTOS_POR_FRAME

    movimiento = datos.reshape(
        frames,
        PUNTOS_POR_FRAME,
        COORDENADAS_POR_PUNTO
    )

    return movimiento