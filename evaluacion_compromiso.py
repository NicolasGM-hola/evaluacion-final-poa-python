def clasificar_compromiso(duracion_seg: float, clics: int) -> str:
    """Clasifica el nivel de compromiso de una sesión según duración y clics."""
    if duracion_seg > 180 and clics > 8:
        return "Alto"
    elif duracion_seg < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(sesiones: list) -> None:
    """Imprime un informe con el ID del cliente y su clasificación de compromiso."""
    print("=== INFORME DE COMPROMISO POR SESIÓN ===")
    print(f"{'ID Cliente':<15} | {'Clasificación':<15}")
    print("-" * 33)

    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15} | {clasificacion:<15}")


def main() -> None:
    # Matriz: [ID del Cliente, Duración de la sesión (seg), Número de clics]
    sesiones = [
        ["CLI-001", 240, 12],  # Alto (>180s y >8 clics)
        ["CLI-002", 45, 10],   # Bajo (<60s)
        ["CLI-003", 120, 2],   # Bajo (<3 clics)
        ["CLI-004", 150, 6],   # Medio (ni Alto ni Bajo)
        ["CLI-005", 300, 5],   # Medio (duración >180s, pero clics no >8)
        ["CLI-006", 190, 9],   # Alto (>180s y >8 clics)
        ["CLI-007", 999, 9],
    ]

    generar_informe(sesiones)


if __name__ == "__main__":
    main()
