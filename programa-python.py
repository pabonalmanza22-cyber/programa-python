# ==============================================================================
# Curso: Fundamentos de Programación (Código: 213022)
# Fase 5 - Evaluación Final POA
# Problema Seleccionado: Problema 1 - Nivel de Compromiso de Clientes
# ==============================================================================

def clasificar_compromiso(duracion: int, clics: int) -> str:
    """
    Función que evalúa el nivel de compromiso de una sesión según su duración y clics.
    
    Lógica de Negocio:
    - "Alto": Duración > 180s Y Clics > 8
    - "Bajo": Duración < 60s O Clics < 3
    - "Medio": Todos los demás casos
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(sesiones: list) -> None:
    """
    Recorre la matriz de sesiones, clasifica cada una e imprime el informe de resultados.
    """
    print("=" * 45)
    print("      INFORME DE COMPROMISO DE CLIENTES     ")
    print("=" * 45)
    print(f"{'ID CLIENTE':<15} | {'CLASIFICACIÓN':<15}")
    print("-" * 45)

    for fila in sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]

        # Llamada a la función/módulo de clasificación
        clasificacion = clasificar_compromiso(duracion, clics)

        print(f"{id_cliente:<15} | {clasificacion:<15}")

    print("=" * 45)


def main():
    # Datos Iniciales (Matriz con 5 filas): [ID Cliente, Duración (s), Clics]
    matriz_sesiones = [
        ["CLI-001", 200, 10], # Esperado: Alto
        ["CLI-002", 45, 5],   # Esperado: Bajo
        ["CLI-003", 120, 5],  # Esperado: Medio
        ["CLI-004", 190, 2],  # Esperado: Bajo
        ["CLI-005", 250, 12]  # Esperado: Alto
    ]

    # Ejecución del informe
    generar_informe(matriz_sesiones)


if __name__ == "__main__":
    main()