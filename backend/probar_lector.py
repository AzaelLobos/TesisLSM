from procesamiento.lector_movimientos import cargar_movimiento


print("Cargando movimiento: ew")


try:

    movimiento = cargar_movimiento("ew")

    print("\nMovimiento cargado correctamente.")

    print(f"Cantidad de frames: {movimiento.shape[0]}")
    print(f"Puntos por frame: {movimiento.shape[1]}")
    print(f"Coordenadas por punto: {movimiento.shape[2]}")

    print(f"\nForma final: {movimiento.shape}")

    print("\nPrimer punto del primer frame:")
    print(movimiento[0, 0])

except Exception as error:

    print("\nERROR:")
    print(error)