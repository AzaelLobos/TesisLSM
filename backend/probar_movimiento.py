from pathlib import Path
import numpy as np

ARCHIVO = (
    Path(__file__).resolve().parent
    / "movimientos"
    / "ew.txt"
)

if not ARCHIVO.exists():
    print("ERROR: no se encontró el archivo")
    print(f"Ruta buscada: {ARCHIVO}")
    exit()

print("Archivo encontrado correctamente.")
print(f"Ruta: {ARCHIVO}")

datos = np.loadtxt(ARCHIVO)

print(f"\nForma original: {datos.shape}")

puntos_por_frame = 21

total_puntos = datos.shape[0]

if total_puntos % puntos_por_frame != 0:
    print("\nERROR:")
    print(
        f"La cantidad de puntos ({total_puntos}) "
        f"no es divisible entre {puntos_por_frame}."
    )
    exit()

frames = total_puntos // puntos_por_frame

print(f"Cantidad de puntos: {total_puntos}")
print(f"Puntos por frame: {puntos_por_frame}")
print(f"Cantidad de frames: {frames}")

movimiento = datos.reshape(
    frames,
    puntos_por_frame,
    3
)

print(f"\nNueva forma: {movimiento.shape}")

primer_frame = movimiento[0]

print("\nPrimer frame:")
print(primer_frame)

primer_punto = movimiento[0, 0]

print("\nPrimer punto del primer frame:")
print(primer_punto)

print("\nProcesamiento terminado correctamente.")