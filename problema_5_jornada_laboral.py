# Nombre del estudiante: Karen Alejandra Morato Robayo
# Grupo: 509
# Programa: Ingeniería de Sistemas
# Código Fuente: Autoría propia
# Problema 5: Control de horas semanales y clasificación de jornada laboral
# Estructura de cada fila: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]

UMBRAL_HORAS_SEMANALES = 40
CANTIDAD_RECURSOS = 4
DIAS_SEMANA = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]


def leer_horas_dia(dia, nombre_recurso):
    """Solicita y valida las horas trabajadas en un día específico."""
    while True:
        try:
            horas = float(input(f"  Horas trabajadas el {dia} para {nombre_recurso}: "))
            if horas < 0:
                print("  Error: las horas no pueden ser negativas. Intenta de nuevo.")
                continue
            # Si es un número entero exacto (ej. 8.0), lo dejamos como int para que se vea más limpio
            return int(horas) if horas.is_integer() else horas
        except ValueError:
            print("  Entrada no valida. Ingresa un numero (por ejemplo, 8 o 7.5).")


def registrar_matriz_recursos(cantidad_recursos=CANTIDAD_RECURSOS):
    """Construye la matriz 4x6 solicitando los datos de cada recurso por teclado."""
    matriz = []
    print("\n--- REGISTRO SEMANAL DE HORAS (LUNES A VIERNES) ---")

    for i in range(1, cantidad_recursos + 1):
        print(f"\nRecurso #{i}")
        while True:
            nombre = input("  Nombre del recurso: ").strip()
            if nombre:
                break
            print("  El nombre no puede estar vacio.")

        fila = [nombre]
        for dia in DIAS_SEMANA:
            horas_dia = leer_horas_dia(dia, nombre)
            fila.append(horas_dia)

        matriz.append(fila)

    return matriz


def calcular_total_horas(horas_diarias):
    """Suma las horas trabajadas de lunes a viernes para un recurso."""
    total = 0
    for hora in horas_diarias:
        total += hora
    return int(total) if isinstance(total, float) and total.is_integer() else total


def clasificar_jornada(total_horas, umbral=UMBRAL_HORAS_SEMANALES):
    """Clasifica la jornada laboral según el total de horas semanales."""
    if total_horas > umbral:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def generar_reporte_semanal(matriz_recursos):
    """Recorre la matriz de recursos y muestra el reporte consolidado en consola."""
    print("\n" + "=" * 68)
    print("REPORTE SEMANAL DE HORAS Y CLASIFICACIÓN DE JORNADA LABORAL")
    print("=" * 68)

    for fila in matriz_recursos:
        nombre_recurso = fila[0]
        horas_diarias = fila[1:]

        total_horas = calcular_total_horas(horas_diarias)
        clasificacion = clasificar_jornada(total_horas)

        print(
            f"Recurso: {nombre_recurso:<15} | Total horas: {total_horas:<5} | Jornada: {clasificacion}"
        )

    print("=" * 68)


def main():
    matriz_recursos = registrar_matriz_recursos()
    generar_reporte_semanal(matriz_recursos)


if __name__ == "__main__":
    main()