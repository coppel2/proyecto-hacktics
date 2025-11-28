import csv
from datetime import datetime

CSV_PATH = "horarios.csv"


def parse_hora(valor):
    """Convierte una cadena HH:MM en un objeto time."""
    return datetime.strptime(valor, "%H:%M").time()


def cargar_horarios():
    """Lee los horarios desde un archivo CSV y devuelve una lista de filas como diccionarios."""
    with open(CSV_PATH, newline='', encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        return list(lector)


def buscar_profesores(filtro_tipo, filtro_valor, dia_semana, hora):
    """
    filtro_tipo: 'nombre', 'area', 'materia'
    filtro_valor: texto a buscar
    dia_semana: int 1-7
    hora: string 'HH:MM'
    """
    hora_consulta = parse_hora(hora)
    resultados = []

    for row in cargar_horarios():
        try:
            dia = int(row["dia_semana"])
        except (TypeError, ValueError):
            continue

        if dia != dia_semana:
            continue

        hora_inicio = parse_hora(row["hora_inicio"])
        hora_fin = parse_hora(row["hora_fin"])

        if not (hora_inicio <= hora_consulta < hora_fin):
            continue

        valor_busqueda = filtro_valor.lower()
        campo = ""

        if filtro_tipo == "nombre":
            campo = row.get("profesor", "")
        elif filtro_tipo == "area":
            campo = row.get("area", "")
        elif filtro_tipo == "materia":
            campo = row.get("materia", "")

        if valor_busqueda not in campo.lower():
            continue

        resultados.append({
            "profesor": row.get("profesor", ""),
            "area": row.get("area", ""),
            "materia": row.get("materia", ""),
            "aula": row.get("aula", ""),
            "edificio": row.get("edificio", ""),
            "tipo_actividad": row.get("tipo_actividad", ""),
            "hora_inicio": row.get("hora_inicio", ""),
            "hora_fin": row.get("hora_fin", ""),
        })

    return resultados


def mostrar_resultados(resultados, hora):
    if not resultados:
        print("\nNo se encontraron clases en este horario. Es probable que el profesor esté libre.")
        return

    print("\nResultados:")
    for row in resultados:
        estado = "En clase" if row.get("tipo_actividad") == "CLASE" else "En asesoría"
        print("-" * 50)
        print(f"Profesor:  {row.get('profesor', '')}")
        print(f"Área:      {row.get('area', '')}")
        print(f"Materia:   {row.get('materia', '')}")
        print(f"Aula:      {row.get('aula', '')} ({row.get('edificio', '')})")
        print(f"Horario:   {row.get('hora_inicio', '')} - {row.get('hora_fin', '')}")
        print(f"Hora de consulta: {hora}")
        print(f"Estado:    {estado}")


def main():
    print("=== Buscador de profesores ===")
    print("1) Buscar por nombre de profesor")
    print("2) Buscar por área")
    print("3) Buscar por materia")
    opcion = input("Elige una opción (1-3): ").strip()

    if opcion == "1":
        filtro_tipo = "nombre"
        filtro_valor = input("Nombre del profesor: ")
    elif opcion == "2":
        filtro_tipo = "area"
        filtro_valor = input("Nombre del área: ")
    elif opcion == "3":
        filtro_tipo = "materia"
        filtro_valor = input("Nombre de la materia: ")
    else:
        print("Opción no válida.")
        return

    print("\nDías: 1=Lunes, 2=Martes, 3=Miércoles, 4=Jueves, 5=Viernes, 6=Sábado, 7=Domingo")
    dia_semana = int(input("Día de la semana (1-7): "))
    hora = input("Hora a consultar (HH:MM, ej. 09:30): ")

    resultados = buscar_profesores(filtro_tipo, filtro_valor, dia_semana, hora)
    mostrar_resultados(resultados, hora)


if __name__ == "__main__":
    main()
