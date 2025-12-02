# 1. Cargar nombre y apellido
def cargar_nombre_apellido(array_nombres:list) -> bool:#VERIFICADA
    """Función que solicita y valida nombres y apellidos, guardándolos en el array recibido.

    Args:
        array_nombres (list): Lista donde se almacenarán los nombres ingresados.

    Returns:
        bool: True si la carga se realizó correctamente, False en caso contrario.
    """
    if type(array_nombres) == list and len(array_nombres) > 0:
        retorno = True
        for i in range(len(array_nombres)):
            nombre_participante = input(f"Ingrese el nombre y apellido del participante {i + 1}: ")

            while not validar_nombre_apellido(nombre_participante): #Repetir mientras sea inválido
                nombre_participante = input("Entrada inválida. Reingrese el nombre y apellido: ")

            array_nombres[i] = nombre_participante
    else:
        retorno = False
    return retorno

# Validar nombre y apellido (un solo espacio y mínimo 3 letras cada uno)
def validar_nombre_apellido(texto: str) -> bool: #VERIFICADA 
    """Función que valida que el texto ingresado sea un nombre y apellido válido.

    Args:
        texto (str): Cadena a validar.

    Returns:
        bool: True si el formato es válido (solo letras, un espacio, y mínimo 3 letras por parte), False si no cumple.
    """
    retorno = True  
    espacio = 0
    letras_nombre = 0
    letras_apellido = 0
    parte_nombre = True

    for caracter in texto:
        ascii = ord(caracter)

        if caracter == " ":
            espacio += 1
            parte_nombre = False
        elif (65 <= ascii <= 90) or (97 <= ascii <= 122):
            if parte_nombre:
                letras_nombre += 1
            else:
                letras_apellido += 1
        else:
            retorno = False   # caracter inválido
            break             # EVITA que siga sumando letras inválidas

    if not (espacio == 1 and letras_nombre >= 3 and letras_apellido >= 3):
        retorno = False
    return retorno

# 2. Cargar calificaciones: 
def cargar_calificaciones(matriz_calificaciones:list, array_nombres:list) -> bool:#VERIFICADA
    """Función que solicita y valida las calificaciones de cada participante, guardándolas en la matriz.

    Args:
        matriz_calificaciones (list): Matriz donde se almacenarán las calificaciones.
        array_nombres (list): Lista con los nombres de los participantes.

    Returns:
        bool:  True si la carga se realizó correctamente, False en caso contrario.
    """
    retorno = False

    if type(matriz_calificaciones) == list and len(matriz_calificaciones) > 0 and type(array_nombres) == list and len(array_nombres) > 0:
        for fil in range(len(matriz_calificaciones)):
            if type(matriz_calificaciones[fil]) == list:
                print("")
                print(f"CARGANDO CALIFICACION DEL PARTICIPANTE {array_nombres[fil]}")
                for col in range(len(matriz_calificaciones[fil])):
                    calificacion_participante = input(f"Ingrese calificacion del jurado {col + 1}: ")                    
                    while not validar_entrero(calificacion_participante,1,10): # repetir mientras la calificacion NO sea válida
                        calificacion_participante = input("Reingrese calificacion válida 1/10: ")

                    matriz_calificaciones[fil][col] = int(calificacion_participante)
                    retorno = True
    return retorno
 
#LA UTILIZO Y REUTILIZO PARA LA CARGA DE CALIFICACIONES Y LA VALIDACION DE OPCION
def validar_entrero(texto: str, valor_minimo:int, valor_maximo:int) -> bool:#VERIFICADA
    """Función que valida si un texto representa un número entero dentro de un rango.

    Args:
        texto (str): Cadena a validar.
        valor_minimo (int): Límite inferior permitido.
        valor_maximo (int): Límite superior permitido.

    Returns:
        bool: True si el texto es un entero dentro del rango, False en caso contrario.
    """
    retorno = False
    es_entero = True
        
    for c in texto: # Validar que todos los caracteres sean dígitos
        if not ("0" <= c <= "9"):
            es_entero = False
   
    if es_entero:  # Si es entero, validamos el rango numérico
        numero = int(texto)
        if valor_minimo <= numero <= valor_maximo:
            retorno = True
        else:
            print(f"ERROR: valor fuera de rango ({valor_minimo}/{valor_maximo}).")
    else:
        print("ERROR: se debe ingresar un número entero.")

    return retorno















