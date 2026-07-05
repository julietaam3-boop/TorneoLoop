Integrantes del grupo:
Facundo Oscar FERREYRA
Gonzalo Benjamin FERREYRA
Erika Arianna HAMABATA
Julieta Andrea MACIEL
Jorge Mauricio MARTINEZ 

Comisión: k1.4 (D)

Descripción General del Sistema

El proyecto consiste en el desarrollo de un sistema implementado en Python, de ejecución por consola, desafío para automatizar y optimizar la gestión de un torneo deportivo amateur. El objetivo principal de la aplicación es brindar una herramienta que permita el registro de equipos, el seguimiento de los encuentros y la generación automática de métricas de rendimiento.
La solución se divide en funciones de responsabilidad única, lo que facilita la lectura, el mantenimiento y la depuración del código. La persistencia temporal de los datos durante la ejecución se logra mediante el uso de arreglos dinámicos(listas) que almacenan registros(diccionarios), modelando de manera eficiente la información de cada equipo participante (nombre, puntos, goles a favor, goles en contra, etc.).
El flujo de ejecución está controlado por un menú interactivo basado en estructuras repetitivas, el cual permite al usuario navegar entre los cuatro módulos principales del sistema:

Módulo de Registro: Permite la carga de nuevos equipos al torneo, incorporando validaciones de entrada para evitar nombres vacíos o registros duplicados mediante búsquedas secuenciales en la estructura de datos principal.

Módulos de Carga de Resultados: Gestiona la actualización del estado del torneo. Recibe los goles de un partido disputado y, mediante estructuras condicionales, determina el resultado (victoria, empate o derrota), actualizando los puntos y la diferencia de goles de los equipos involucrados. Este módulo incluye un manejo básico de excepciones para prevenir errores de tipo de dato (por ejemplo, el ingreso de caracteres alfanuméricos en lugar de enteros).

Módulo de Posiciones: Encargado de la visualización del estado competitivo. Implementa lógica de ordenamiento descendente utilizando criterios múltiples (puntos como clave principal y diferencia de goles como clave secundaria) para generar y formatear una tabla de posiciones alineada y clara para el usuario.

Módulo de Procesos Estadísticos: Recorre el arreglo de equipos utilizando contadores y acumuladores para calcular métricas globales del torneo, tales como la cantidad total de partidos disputados, la sumatoria histórica de goles y el promedio de goles por encuentro, brindando un resumen integral del evento.



Instrucciones de Ejecución
Para garantizar el correcto funcionamiento del sistema de Gestión de Torneo, el usuario debe respetar el flujo lógico de las operaciones, ya que algunas opciones dependen de que se hayan cargado datos previamente. 

A continuación se detalla el uso esperado:

1 Registros Inicial (Opcion 1: Registrar nuevo equipo): 
Al iniciar un nuevo torneo, la primera acción obligatoria es dar de alta a los participantes. El usuario debe ingresar el nombre de cada equipo (es necesario que se ingresen mínimo 2 equipos). El sistema validará automáticamente que no se ingresen nombres vacíos y que no existan equipos duplicados.

2 Desarrollo del Torneo (Opción 2: Carga de resultados)
Una vez que los equipos están registrados, se pueden registrar los encuentros. El usuario deberá tipear el nombre del equipo local y del equipo visitante (los cuales deben coincidir con los registrados en el paso anterior), y luego ingresar la cantidad de goles que marcó cada uno. El sistema se encarga de manera interna de asignar 3 puntos al ganador, 1 punto en caso de empate, y de actualizar las diferencias de goles.

3 Monitoreo de Posiciones (Opción 3: Ver tabla de posiciones)
En cualquier momento durante el desarrollo del torneo, el usuario puede consultar esta opción para visualizar el estado de la competencia. El sistema imprimirá por consola una tabla formateada y ordenada automáticamente, priorizando a los equipos con mayor cantidad de puntos y utilizando la diferencia de goles como criterio de desempate.

4 Resumen de Rendimiento (Opción 4: Ver estadísticas generales)
Esta opción funciona como un reporte global. Al seleccionarla, el sistema calcula e imprime un resumen del evento en tiempo real, mostrando la cantidad total de equipos inscriptos, cuántos partidos se han disputado en total, la sumatoria de todos los goles marcados en el torneo y el promedio de goles por partido.

5 Cierre del Sistema (Opción 5: Salir)
Permite finalizar la ejecución del programa de manera segura. Cabe destacar que, al tratarse de un sistema con almacenamiento temporal en memoria (uso de lista y registros), los datos cargados se reinician al cerrar la aplicación.

Uso de la Inteligencia Artificial
Durante el desarrollo de este proyecto, utilizamos herramientas de Inteligencia Artificial (específicamente Gemini y Chat GPT) como asistentes de programación y aprendizaje.
En una primera instancia, la IA resultó de gran utilidad para proponer la estructura base del código, la cual posteriormente fue modificada y adaptada por el equipo para cumplir con los requerimientos específicos del escenario asignado. Durante este proceso de adaptación surgieron diversos errores (tanto de sintaxis como lógicos), los cuales pudimos depurar e identificar gracias a las explicaciones detalladas proporcionadas por la IA. Esto nos permitió comprender el origen de los fallos, así como también el funcionamiento de estructuras y funciones específicas del lenguaje Python (como el manejo de diccionarios, f-strings y ordenamiento de listas).
Además, la inteligencia artificial se implementó como una herramienta de apoyo complementaria para asimilar el flujo de trabajo con Git y GitHub, facilitando nuestra comprensión sobre la gestión de repositorios, y la correcta aplicación de commits.
