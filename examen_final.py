# examen_final.py
# Examen final - Gestión de pacientes con Árbol Binario de Búsqueda, archivos de texto y Git

class NodoPaciente:
    def __init__(self, dni, nombre, prioridad):
        self.dni = dni              # int
        self.nombre = nombre        # str
        self.prioridad = prioridad  # int (1 = baja, 2 = media, 3 = alta, por ejemplo)
        self.izq = None
        self.der = None


def insertar_paciente(raiz, paciente):
    """Inserta un paciente en el ABB ordenado por dni.
    Esta función YA está implementada para el examen.
    No modificar.
    """
    if raiz is None:
        return paciente

    if paciente.dni < raiz.dni:
        raiz.izq = insertar_paciente(raiz.izq, paciente)
    elif paciente.dni > raiz.dni:
        raiz.der = insertar_paciente(raiz.der, paciente)
    # Si el dni es igual, no insertamos duplicado (se podría actualizar, pero no es el objetivo aquí).
    return raiz


def cargar_pacientes_desde_archivo(ruta_archivo):
    """Lee el archivo pacientes.txt y construye el ABB de pacientes.
    Formato de cada línea: dni;nombre;prioridad
    """
    raiz = None

    try:
        with open(ruta_archivo, "r", encoding="utf-8") as f:
            for linea in f:
                linea = linea.strip()
                if not linea:
                    continue

                partes = linea.split(";")
                if len(partes) != 3:
                    # Línea mal formada, se ignora
                    continue

                dni_str, nombre, prioridad_str = partes
                try:
                    dni = int(dni_str)
                    prioridad = int(prioridad_str)
                except ValueError:
                    # Datos inválidos, se ignora la línea
                    continue

                nuevo = NodoPaciente(dni, nombre, prioridad)
                raiz = insertar_paciente(raiz, nuevo)

    except FileNotFoundError:
        print(f"Archivo no encontrado: {ruta_archivo}")

    return raiz


# =======================
# FUNCIONES A COMPLETAR POR EL ESTUDIANTE
# =======================


def buscar_paciente(raiz, dni_busqueda):
    """TODO:
    Implementar la búsqueda de un paciente en el ABB por su DNI.
    Debe devolver el nodo encontrado o None si no existe.

    Usar la propiedad del ABB:
    - si dni_busqueda < raiz.dni -> buscar en raiz.izq
    - si dni_busqueda > raiz.dni -> buscar en raiz.der
    - si son iguales -> devolver raiz
    """
    # TODO: escribir aquí tu solución
    pass


def mostrar_pacientes_inorden(raiz):
    """TODO:
    Recorrer el ABB en inorden e imprimir cada paciente en formato:
    DNI - Nombre - Prioridad

    Recordar el orden del recorrido inorden:
    - inorden(subárbol izquierdo)
    - visitar nodo actual
    - inorden(subárbol derecho)
    """
    # TODO: escribir aquí tu solución
    pass


def generar_reporte_prioridad_alta(raiz, ruta_salida, prioridad_minima):
    """TODO:
    Generar un archivo de texto con los pacientes cuya prioridad
    sea mayor o igual a prioridad_minima.

    Parte obligatoria:
    - Abrir el archivo con modo "w" y encoding "utf-8".
    - Recorrer el ABB (puedes usar un recorrido inorden).
    - Por cada paciente que cumpla la condición, escribir una línea, por ejemplo:
      dni;nombre;prioridad

    Parte opcional (nivel intermedio+):
    - Al final, volver a abrir el archivo en modo "a" y agregar una línea resumen, por ejemplo:
      TOTAL_PACIENTES_REPORTE:X
    """
    # TODO: escribir aquí tu solución
    pass


def contar_pacientes_hoja(raiz):
    """TODO:
    Devolver la cantidad de nodos hoja del ABB de pacientes.

    Un nodo hoja es aquel que no tiene hijo izquierdo ni derecho.
    Pista:
    - Si raiz es None -> 0
    - Si raiz.izq es None y raiz.der es None -> 1
    - En otro caso -> contar en subárbol izquierdo + subárbol derecho
    """
    # TODO: escribir aquí tu solución
    pass


# =======================
# MENÚ Y PROGRAMA PRINCIPAL
# =======================


def mostrar_menu():
    print("\n=== Menú - Gestión de pacientes ===")
    print("1. Mostrar contenido original de pacientes.txt")
    print("2. Listar pacientes ordenados por DNI (inorden)")
    print("3. Generar reporte de prioridad alta en archivo")
    print("4. Mostrar cantidad de pacientes hoja en el árbol")
    print("0. Salir")


def main():
    ruta_pacientes = "pacientes.txt"
    raiz = cargar_pacientes_desde_archivo(ruta_pacientes)

    if raiz is None:
        print("No se pudo cargar el árbol de pacientes.")
    else:
        print("Árbol de pacientes cargado desde pacientes.txt")

    while True:
        mostrar_menu()
        opcion = input("Elija una opción: ").strip()

        if opcion == "1":
            # Versión inicial del esqueleto:
            # Muestra todos los registros tal como están en el archivo pacientes.txt.
            # En el examen, el estudiante deberá MODIFICAR esta opción para que:
            # 1) Pida un DNI al usuario.
            # 2) Use buscar_paciente(raiz, dni) para mostrar solo ese paciente.
            print("\nListado de pacientes desde el archivo (formato original):")
            try:
                with open(ruta_pacientes, "r", encoding="utf-8") as f:
                    for linea in f:
                        linea = linea.strip()
                        if linea:
                            print(linea)
            except FileNotFoundError:
                print(f"No se pudo abrir el archivo {ruta_pacientes}")

        elif opcion == "2":
            # TODO:
            # Llamar a mostrar_pacientes_inorden(raiz) para listar
            # los pacientes ordenados por DNI usando el ABB.
            pass

        elif opcion == "3":
            # Versión inicial del esqueleto:
            # Solo mostramos un mensaje. Aquí NO se genera todavía el archivo.
            # En el examen, deberás:
            # 1) Pedir prioridad_minima al usuario.
            # 2) Llamar a generar_reporte_prioridad_alta(...)
            # 3) Mostrar un mensaje de éxito.
            print("Aquí se generará el reporte de prioridad alta (por implementar).")

        elif opcion == "4":
            # TODO:
            # Llamar a contar_pacientes_hoja(raiz) y mostrar el resultado
            # en pantalla, por ejemplo:
            # hojas = contar_pacientes_hoja(raiz)
            # print(f"Cantidad de pacientes hoja: {hojas}")
            pass

        elif opcion == "0":
            print("Saliendo del programa...")
            break

        else:
            print("Opción inválida, intente de nuevo.")


if __name__ == "__main__":
    main()
