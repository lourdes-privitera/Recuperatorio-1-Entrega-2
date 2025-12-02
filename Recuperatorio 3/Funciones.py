from Inputs import *

def mostrar_menu():
    print("")  
    print("-------------MENU COMPETENCIA------------")    
    print("1. Cargar Participantes")
    print("2. Cargar Calificaciones")
    print("3. Mostrar Calificaciones")
    print("4. Participantes con promedio mayor a 4")
    print("5. Participantes con promedio mayor a 8")
    print("6. Jurado más estricto")
    print("7. Mostrar ganador") 
    print("8. Buscar participante por apellido")
    print("9. Ordenar array de números")
    print("10. SALIR.")    

#--------------------------------------CARGAS Y MOSTRAR (30 %)-------------------
def crear_matriz(cantidad_filas:int,cantidad_columnas:int,valor_inicial:any) -> list:
    """Función que crea y devuelve una matriz inicializada con un valor dado.

    Args:
        cantidad_filas (int): Número de filas de la matriz.
        cantidad_columnas (int): Número de columnas de la matriz.
        valor_inicial (any): Valor con el que se inicializarán todas las posiciones.

    Returns:
        list: Matriz generada con el tamaño y el valor inicial indicados.
    """
    matriz = []

    for i in range(cantidad_filas):
        fila = [valor_inicial] * cantidad_columnas
        matriz += [fila]

    return matriz

def crear_array(cantidad_de_elementos:int,valor_inicial:any)-> list:
    """Función que crea y devuelve un array inicializado con un valor dado.

    Args:
        cantidad_de_elementos (int): Cantidad de posiciones del array.
        valor_inicial (any): Valor con el que se inicializarán todos los elementos.

    Returns:
        list: Array generado con el valor inicial indicado.
    """

    array = [valor_inicial] * cantidad_de_elementos

    return array

#3 Si bien son parecidas, son funciones individuales

#PASO F Esta es una función puntual, para algo especifico (opcion 3)
def mostrar_carlificaciones(matriz_calificaciones:list, array_nombres:list) -> bool:
    """Función que muestra las calificaciones de todos los participantes.

    Args:
        matriz_calificaciones (list): Matriz con las calificaciones de cada participante.
        array_nombres (list): Lista con los nombres completos de los participantes.

    Returns:
        bool: True si se mostraron las calificaciones correctamente, False en caso contrario.
    """
    retorno = False

    if type(matriz_calificaciones) == list and len(matriz_calificaciones) > 0 and type(array_nombres) == list and len(array_nombres) > 0:
        for i in range(len(array_nombres)):
            if type(matriz_calificaciones[i]) == list:
                print("")                              
                mostrar_carlificacion(array_nombres, matriz_calificaciones, i) # Mostrar calificaciones
                retorno = True
    return retorno

#PASO E
# Esta la utilizo en más de una ocacion (4,5,7)
def mostrar_carlificacion(array_nombres:list, matriz_calificaciones:list, indice:int) -> bool:
    """Función que muestra el nombre, apellido y todas las calificaciones de un participante.

    Args:
        array_nombres (list): Lista con los nombres completos de los participantes.
        matriz_calificaciones (list): Matriz con las calificaciones otorgadas por los jurados.
        indice (int): Posición del participante a mostrar.

    Returns:
        bool: True si la información se mostró correctamente, False en caso contrario.
    """
    retorno = False

    if type(matriz_calificaciones) == list and len(matriz_calificaciones) > 0 and type(array_nombres) == list and len(array_nombres) > 0 and type(matriz_calificaciones[indice]) == list:       
        nombre = separar_nombre_de_apellido(array_nombres,indice, "nombre")  # REUTILIZO
        apellido= separar_nombre_de_apellido(array_nombres,indice, "apellido") # REUTILIZO
        print(f"Nombre: {nombre}")
        print(f"Apellido: {apellido}")

        for col in range(len(matriz_calificaciones[0])): # Mostrar calificaciones
            print(f"CALIFICACION JURADO {col + 1}: {matriz_calificaciones[indice][col]}")
        print(f"PROMEDIO CALIFICACIONES: {calcular_promedio_calificaciones(matriz_calificaciones, indice)}")
        retorno = True
    return retorno

#PASO D
def calcular_promedio_calificaciones (matriz_calificaciones:list, indice:int) -> float | int :
    """Función que calcula el promedio de calificaciones de un participante dado.

    Args:
        matriz_calificaciones (list): Matriz que contiene todas las calificaciones.
        indice (int): Índice del participante cuya fila se promedia.

    Returns:
        float | int: Promedio de las calificaciones del participante.
    """

    suma_total_calificaciones = sumar_fila(matriz_calificaciones,indice)
    indices_totales = contar_indices_fila(matriz_calificaciones,indice)
    promedio_calificaciones = calcular_promedio(suma_total_calificaciones,indices_totales)

    return promedio_calificaciones
        
#PASO A 
def calcular_promedio(acumulador:int,contador:int) -> float | int | str:
    """Función que calcula el promedio entre un acumulador y un contador.

    Args:
        acumulador (int): Suma total de los valores.
        contador (int): Cantidad de elementos sumados.

    Returns:
        float | int | str: El promedio calculado; entero si da exacto, float si no es exacto, o "ERROR" si el contador es cero.
    """

    if contador != 0:
        promedio = acumulador / contador
        if promedio == int(promedio):
            promedio = int(promedio)
    else:
        promedio = "ERROR"

    return promedio
#print(calcular_promedio(50,5)) #VERIFICA EL PROMEDIO

#PASO B
# Para calcular la suma total de puntuacion de cada participante  
def sumar_fila(matriz:list,indice_fila:int) -> int | float:
    """Función que suma todos los valores numéricos de una fila específica de una matriz.

    Args:
        matriz (list):  Matriz de la cual se tomará la fila.
        indice_fila (int): Índice de la fila a sumar.

    Returns:
        int | float: La suma de los valores numéricos de la fila indicada.
    """
    suma = 0    
    
    if type(matriz) == list and indice_fila >= 0 and indice_fila < len(matriz): #verifico que la matriz sea una lista
            if type (matriz[indice_fila]) == list: 
                for col in range (len(matriz[indice_fila])):
                    if type (matriz[indice_fila][col]) == int or type (matriz[indice_fila][col]) ==float: #verifico que la matriz tenga enteros o flotantes antes de sumar para que no rompa
                        suma += matriz[indice_fila][col] #sumo cada valor 

    return suma

#PASO C
# PARA CONTAR CANTIDAD DE INDICES X FILA Y DIVIDIR EN PROMEDIO
def contar_indices_fila (matriz:list, fil: int ) -> int:
    """Función que cuenta la cantidad de elementos en una fila específica de una matriz.

    Args:
        matriz (list): Matriz de la cual se obtiene la fila.
        fil (int): Índice de la fila a evaluar.

    Returns:
        int: Cantidad de elementos (columnas) en la fila indicada.
    """

    if type(matriz) == list:
        indices_totales_fila = len(matriz[fil])
    else:
        print("ERROR NO ES UNA LISTA ")

    return indices_totales_fila

def separar_nombre_de_apellido(array_nombres:list, indice:int, modo:str) -> str:
    """Función que separa el nombre y el apellido de un participante y devuelve uno de ellos según el modo indicado.

    Args:
        array_nombres (list): Lista con los nombres completos de los participantes.
        indice (int): Posición del participante dentro de la lista.
        modo (str): Indica qué devolver: "nombre" o "apellido".

    Returns:
        str: El nombre o el apellido separado, o "ERROR" si no se encuentra apellido.
    """
    nombre = ""
    apellido = ""
    espacio = False
    texto = array_nombres[indice]  # obtenemos el nombre completo desde el array

    for c in texto:  # Separar el nombre del apellido 
        if c == " ":
            espacio = True
        else:
            if espacio == False:
                nombre += c
            else:
                apellido += c

    if apellido == "":  # Si no encontró apellido, NO funciona
        retorno = "ERROR"
    else:
        if modo == "nombre":  # Mostrar según el modo pedido            
            retorno = nombre

        elif modo == "apellido":            
            retorno = apellido

    return retorno


#--------------------------------------Filtros (50 %)------------------------------
#1. Participantes con promedio mayor a 4 // 2. Participantes con promedio mayor a 8
def mostrar_promedios_mayores(matriz_calificaciones:list,array_nombres:list, promedio_minimo:int|float) -> bool:
    """Función que muestra los participantes cuyo promedio supera un valor mínimo dado.

    Args:
        matriz_calificaciones (list): Matriz con las calificaciones de cada participante.
        array_nombres (list): Lista con los nombres completos de los participantes.
        promedio_minimo (int | float): Valor mínimo de promedio para mostrar.

    Returns:
        bool: True si se mostró al menos un participante, False en caso contrario.
    """
    retorno = False

    if type(matriz_calificaciones) == list and len (matriz_calificaciones) > 0 and type(array_nombres) == list and len(array_nombres) > 0:
        for i in range(len(matriz_calificaciones)):
            promedio = calcular_promedio_calificaciones(matriz_calificaciones,i)            
            if promedio > promedio_minimo:
                mostrar_carlificacion(array_nombres, matriz_calificaciones,i)
                retorno = True 

    return retorno

#3. Jurado más estricto
#PROMEDIO POR COLUMNA
def sumar_columna(matriz:list,indice_columna:int) -> int | float:
    """Función que suma todos los valores numéricos de una columna específica de una matriz.

    Args:
        matriz (list): Matriz de la cual se tomará la columna.
        indice_columna (int): Índice de la columna a sumar.

    Returns:
        int | float: Suma de los valores numéricos de la columna indicada.
    """
    suma = 0

    if type(matriz) == list : #verifico que sea lista
        for fil in range(len(matriz)): #recorro fila x fila
            if indice_columna < len(matriz[fil]) and indice_columna >= 0 and type(matriz[fil]) == list: #verifico que el indice no este fuera de rango y sea una lista 
                if type (matriz[fil][indice_columna]) == int or type (matriz[fil][indice_columna]) == float: #verifico que la matriz tenga enteros o flotantes antes de sumar para que no rompa
                    suma += matriz[fil][indice_columna]  

    return suma

#CALCULO VALOR MINIMO DE LA COLUMNA EN LA MATRIZ (SOLO NUMERO) 
#ACUMULAR CADA COLUMNA DE LA MATRIZ
def calcular_minimo_columna(matriz:list) -> int | float:
    """Función que calcula el valor mínimo entre las sumas de todas las columnas de una matriz.


    Args:
        matriz (list): Matriz sobre la cual se evaluarán las columnas.

    Returns:
        int | float: La suma mínima encontrada entre todas las columnas.
    """
    bandera_minimo = False

    for col in range(len(matriz[0])):
        suma = sumar_columna(matriz,col)
        if bandera_minimo == False:
            minimo = suma
            bandera_minimo = True
        else:
            if suma < minimo:
                minimo = suma

    return minimo

# TENIENDO EL NUMERO MINIMO PUEDO BUSCAR DENTRO DE LA MATRIZ SI HAY coincidencias(+ DE 1)
def definir_jurado_mas_estricto(matriz_calificaciones:list) -> bool:
    """Función que identifica y muestra qué jurado(s) resultaron más estrictos, es decir, aquellos cuya suma de calificaciones es la más baja.

    Args:
        matriz_calificaciones (list): Matriz con las calificaciones otorgadas por cada jurado.

    Returns:
        bool: True si se pudo determinar el jurado más estricto, False en caso contrario.
    """

    if type (matriz_calificaciones) == list:
        retorno = True
        valor_minimo = calcular_minimo_columna(matriz_calificaciones)
        print("-----EL/LOS JURADO/S MÁS ESTRICTO/S ES/SON-----  ")

        for col in range(len(matriz_calificaciones[0])):
            suma = sumar_columna(matriz_calificaciones,col)
            if valor_minimo == suma:
                print("")
                print(f"JURADO {col+1}")
                print("---------------------------")
                print("")                            
    else:
        retorno = False

    return retorno

# 4. Mostrar ganador
# PRIMERO BUSCO LOS PROMEDIO MAS ALTOS (MAXIMOS)
def calcular_promedio_maximo(matriz_calificaciones: list) -> float | int:
    """Función que calcula el promedio más alto entre todos los participantes.

    Args:
        matriz_calificaciones (list): Matriz con las calificaciones de cada participante.

    Returns:
        float | int: El promedio máximo encontrado.
    """
    bandera_maximo = False
    
    for fil in range(len(matriz_calificaciones)):
        promedio = calcular_promedio_calificaciones(matriz_calificaciones, fil)

        if bandera_maximo == False:
            maximo = promedio
            bandera_maximo = True
        else:
            if promedio > maximo:
                maximo = promedio

    return maximo

# DEFINO LOS GANADORES TENIENDO EN CUENTA SI HAY coincidenciasE ENTRE MAS DE UNO 
def definir_ganadores(matriz_calificaciones: list, array_nombres: list) -> bool:
    """Función que determina y muestra al/los ganador(es) de la competencia según el promedio más alto.

    Args:
        matriz_calificaciones (list): Matriz con las calificaciones de cada participante.
        array_nombres (list): Lista con los nombres de los participantes.

    Returns:
        bool: True si se procesó correctamente, False en caso contrario.
    """
    retorno = False

    if type(matriz_calificaciones) == list and type(array_nombres) == list:
        retorno = True
        promedio_max = calcular_promedio_maximo(matriz_calificaciones)
        print("-----GANADOR/ES DE LA COMPETENCIA-----")
        bandera_empate = False
        ganador_encontrado = False   # Para saber si ya mostramos uno
        for fil in range(len(matriz_calificaciones)):
            promedio = calcular_promedio_calificaciones(matriz_calificaciones, fil)
            if promedio == promedio_max:                
                if ganador_encontrado == True: # Si ya había un ganador antes hay empate
                    bandera_empate = True               
                print(f"- {array_nombres[fil]} (PROMEDIO: {promedio})")  # Mostrar ganador
                print("---------------------------")
                ganador_encontrado = True        
        if bandera_empate == True: # Si hubo más de un ganador → mostrar mensaje de empate
            print("")
            print("HUBO UN EMPATE: HAY QUE DEFINIR GANADOR")
            print("---------------------------")
            
    return retorno

#5. Buscar participante por apellido: 
def convertir_a_minuscula_por_ascii(texto: str) -> str:
    """Función que convierte un texto a minúsculas utilizando el código ASCII.

    Args:
        texto (str): Cadena a convertir.

    Returns:
        str: Cadena resultante en minúsculas.
    """
    resultado = ""

    for c in texto:
        codigo = ord(c)
        if 65 <= codigo <= 90:  # A-Z
            codigo += 32        # Convertir a a-z
        resultado += chr(codigo)

    return resultado

def buscar_participante_por_apellido(apellido_participante:str,matriz_calificaciones:list,array_nombres:list) -> bool:
    """Función que busca participantes por apellido (coincidencia parcial) y muestra sus calificaciones.

    Args:
        apellido_participante (str): Apellido o parte del apellido a buscar.
        matriz_calificaciones (list): Matriz con las calificaciones de los participantes.
        array_nombres (list): Lista con los nombres completos de los participantes.

    Returns:
        bool: True si se encontró al menos un participante, False en caso contrario.
    """
    retorno = False

    if type(matriz_calificaciones) == list and len(matriz_calificaciones) > 0 and type(array_nombres) == list and len(array_nombres) > 0:

        for i in range(len(array_nombres)):                      
            apellido = separar_nombre_de_apellido(array_nombres,i,"apellido") # separar nombre y apellido 

            if crear_subcadena(apellido_participante, apellido): # búsqueda parcial 

                print("---------------------------")
                mostrar_carlificacion(array_nombres, matriz_calificaciones, i)
                print("---------------------------")
                print("")
                retorno = True

    return retorno

def crear_subcadena(busqueda:str, texto:str) -> bool:
    """Función que verifica si una cadena está contenida dentro de otra, realizando una búsqueda manual y sin distinguir mayúsculas/minúsculas.

    Args:
        busqueda (str): Subcadena que se desea encontrar.
        texto (str): Cadena donde se realizará la búsqueda.

    Returns:
        bool: True si la subcadena aparece en el texto, False en caso contrario.
    """
    # compara si 'patron' aparece en 'texto' 
    # ambas cadenas se pasan a minúsculas con función ASCII y luego se hace búsqueda manual
    retorno = False
    busqueda_convertida = convertir_a_minuscula_por_ascii(busqueda)
    texto_convertido = convertir_a_minuscula_por_ascii(texto)

    len_busqueda_convertida = 0
    for _ in busqueda_convertida:
        len_busqueda_convertida += 1

    len_texto_convertido = 0
    for _ in texto_convertido:
        len_texto_convertido += 1

    if len_busqueda_convertida == 0 or len_texto_convertido == 0 or len_busqueda_convertida > len_texto_convertido:
        retorno= False
    else:
        for fil in range(0, len_texto_convertido - len_busqueda_convertida + 1): # búsqueda manual: probar en cada movimiento
            coincidencias = True
            for col in range(0, len_busqueda_convertida):
                if texto_convertido[fil + col] != busqueda_convertida[col]:
                    coincidencias = False
                    break
            if coincidencias:
                retorno = True
                break
        
    return retorno

#--------------------------------------Ordenamiento (20 %)---------------------------
def ordenar_array(array:list) -> bool:
    """Función que ordena los elementos de un array de forma ascendente, realizando una comparación manual entre elementos.

    Args:
        array (list): Lista de elementos a ordenar.

    Returns:
        bool: True si el array es válido y fue ordenado correctamente. False si la lista es inválida o está vacía.
    """

    if type(array) == list and len(array) > 0:
        retorno = True
        for izq in range(len(array)-1):
            for der in range(izq+1,len(array)):
                if array[izq] < array[der]: #CAMBIO EL SIGNO PARA ORDENAR DE MENOR A MAYOR
                    aux = array[izq]
                    array[izq] = array[der]
                    array[der] = aux                    
    else:
        retorno = False 

    return retorno











