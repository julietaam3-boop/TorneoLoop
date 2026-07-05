def mostrar_menu():             #funcion q muestra las opciones del menu principal
    print("Gestion de Torneo Amateur")
    print("1. Registrar nuevo equipo")
    print("2. Cargar resultado de partido")
    print("3. Ver tabla de posiciones")
    print("4. Ver estadisticas generales")
    print("5. Salir")
def registrar_equipo(lista_torneo):             #funcion que registra un nuevo equipo validando que no exista previamente
    nombre = input("Ingrese el nombre del equipo a registrar:").strip().upper()
 
    if not nombre:             #verificar que el nombre no esta vacio
        print("Error: El nombre del equipo no puede estar vacio.")
        return

    for equipo in lista_torneo:            #ciclo para verificar si el equipo ya existe
        if equipo["nombre"] == nombre:
            print("Error: El equipo ya se encuentra registrado")
            return

    #estructura "diccionario" registro del equipo
    nuevo_equipo = {
        "nombre": nombre,
        "puntos": 0,
        "partidos_jugados": 0,
        "goles_favor": 0,
        "goles_contra": 0,
        "diferencia_goles": 0,
    }

    lista_torneo.append(nuevo_equipo)          #agrega a la lista de Torneo
    print(f"Equipo '{nombre}' registrado con exito")

def buscar_equipo(lista_torneo, nombre):             #funcion auxiliar para encontrar un equipo en la lista
    for equipo in lista_torneo:
        if equipo["nombre"] == nombre:
            return equipo
    return None

def cargar_resultado(lista_torneo):             #carga los goles de un partido y actualiza las estadisticas de los equipos
    if len(lista_torneo) < 2:
        print("Error: Se necesita al menos 2 equipos registrados para jugar un partido")
        return

    equipo1_nombre = input("Ingrese el nombre del EQUIPO LOCAL: ").strip().upper()
    equipo1 = buscar_equipo(lista_torneo, equipo1_nombre)

    equipo2_nombre = input("Ingrese el nombre del EQUIPO VISITANTE: ").strip().upper()
    equipo2 = buscar_equipo(lista_torneo, equipo2_nombre)

    if not equipo1 or not equipo2:
        print("Error: Uno o ambos equipos no estan registrados.")
        return
    if equipo1_nombre == equipo2_nombre:
        print("Error: Un equipo no puede jugar contra si mismo.")
        return

    try:           #manejo de errores al ingresar los goles (validacion de tipo de dato)
        goles1 = int(input(f"Goles de {equipo1_nombre}: "))
        goles2 = int(input(f"Goles de {equipo2_nombre}: "))

        if goles1 < 0 or goles2 < 0: 
            print("Error:La cantidad de goles no puede ser negativa.")
            return
    except ValueError:
        print("Error: Debe ingresar un numero entero para los goles.")
        return

    #actualizacion de contadores y acumuladores (partidos y goles)
    equipo1["partidos_jugados"] += 1
    equipo2["partidos_jugados"] += 1

    equipo1["goles_favor"] += goles1
    equipo1["goles_contra"] += goles2
    equipo1["diferencia_goles"] = equipo1["goles_favor"] - equipo1["goles_contra"]

    equipo2["goles_favor"] += goles2
    equipo2["goles_contra"] += goles1
    equipo2["diferencia_goles"] = equipo2["goles_favor"] - equipo2["goles_contra"]

    if goles1 > goles2:            #estructura condicional para determinar ganador y asignar puntos
        equipo1["puntos"] += 3
        print(f"Victoria para {equipo1_nombre}")
    elif goles2 > goles1:
        equipo2["puntos"] += 3
        print(f"Victoria para {equipo2_nombre}")
    else:
        equipo1["puntos"] += 1
        equipo2["puntos"] += 1
        print("El partido termino en empate")

def mostrar_tabla(lista_torneo):            #funcion que orndena y muestra la tabla de posiciones
    if not lista_torneo:
        print("Todavia no hay equipos regsitrados en el torneo")
        return

    torneo_ordenado = sorted(lista_torneo, key=lambda x: (x["puntos"], x["diferencia_goles"]), reverse=True)

    print("Tabla de posiciones")
    print(f"{'Equipo':<15} | {'PTS':<3} | {'PJ':<2} | {'GF':<2} | {'GC':<2} | {'DG':<3}")
 
    for eq in torneo_ordenado:
        print(f"{eq['nombre']:<15} | {eq['puntos']:<3} | {eq['partidos_jugados']:<2} | {eq['goles_favor']:<2} | {eq['goles_contra']:<2} | {eq['diferencia_goles']:<3}")

def mostrar_estadisticas(lista_torneo):          #calcula y muestra estadisticas generales usando acumuladores
    if not lista_torneo:
        print("No hay equipos registrados para mostrar estadisticas")
        return

    total_partidos = sum(eq["partidos_jugados"] for eq in lista_torneo) // 2 ##se divide por 2 porque cada partido suma 1 a dos equipos
    total_goles = sum(eq["goles_favor"] for eq in lista_torneo)

    print("Estadisticas Generales")
    print(f"Total de equipo insciptos: {len(lista_torneo)}")
    print(f"Total de partidos jugados: {total_partidos}")
    print(f"Total de goles marcados en el torneo: {total_goles}")
    if total_partidos > 0: 
        promedio = total_goles / total_partidos
        print(f"Promedio de goles por partido: {promedio:.2f}")
def main():          # Funcion principal que controla el flujo del programa
     # lista principal que almacenara los "registros" (diccionarios) de cada equipo
    lista_torneo = []

    # estructura repetitiva principal del programa
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion (1-5): ").strip()

        if opcion == '1':
            registrar_equipo(lista_torneo)
        elif opcion == '2':
            cargar_resultado(lista_torneo)
        elif opcion == '3':
            mostrar_tabla(lista_torneo)
        elif opcion == '4':
            mostrar_estadisticas(lista_torneo)
        elif opcion == '5':
            print("Simulacion Finalizada")
            break
        else:
            print("Opcion invalida. Ingrese un numero del 1 al 5.")
# punto de entrada del programa
if __name__ == "__main__":
    main()