from Funciones import *
from Inputs import *

array_nombres = crear_array(6, "")
matriz_calificaciones = crear_matriz(6,3,0)

bandera_participantes = False
bandera_calificaciones = False
array = [2,6,3,4,7,10]


#DATOS HARCODEADOS SOLO PARA PROBAR FUNCIONAMIENTO DEL CODIGO
# array_nombres = ["Pepe Casas","Juan Perez", "Nora Lio","Pancho Casas","Azul PereS", "Carlos Lios" ]
# matriz_calificaciones =[
#     [10,10,9], 
#     [8,9,8],
#     [4,6,6], 
#     [3,2,4], 
#     [9,8,8], 
#     [9,10,10],
#     ]
# bandera_participantes = True
# bandera_calificaciones = True
# #print(calcular_minimo_columna(matriz_calificaciones))



while True:
    mostrar_menu()
    opcion = input("Seleccionar opcion: ")
    

    while not validar_entrero(opcion, 1, 10):
        opcion = input("Reingrese una opcion valida:  ")

    opcion = int(opcion)
        
    if opcion == 1:
        if cargar_nombre_apellido(array_nombres) == True:
            print("---------------------------")
            print("Carga realizada con exito!")
            print("---------------------------")
            bandera_participantes = True
        else:
            print("ERROR al realizar la carga")

    elif opcion == 2 and bandera_participantes == True:
        if cargar_calificaciones(matriz_calificaciones,array_nombres) == True:
            print("---------------------------")
            print("Carga realizada con exito!")
            print("---------------------------")
            bandera_calificaciones = True
        else:
            print("ERROR en la carga")

    elif opcion == 3 and bandera_participantes == True and bandera_calificaciones == True:
        if mostrar_carlificaciones(matriz_calificaciones,array_nombres) == False:
            print("ERROR AL MOSTRAR LAS CALIFICACIONES")

    elif opcion == 4 and bandera_participantes == True and bandera_calificaciones == True:
        print("---------------------------")
        if mostrar_promedios_mayores(matriz_calificaciones, array_nombres,4) == False:
            print("---------------------------")
            print("NO HAY PROMEDIOS MAYORES A 4")

    elif opcion == 5 and bandera_participantes == True and bandera_calificaciones == True:
        print("---------------------------")
        if mostrar_promedios_mayores(matriz_calificaciones, array_nombres,8) == False:
            print("---------------------------")
            print("NO HAY PROMEDIOS MAYORES A 8")

    elif opcion == 6 and bandera_participantes == True and bandera_calificaciones == True:
        definir_jurado_mas_estricto(matriz_calificaciones)

    elif opcion == 7 and bandera_participantes == True and bandera_calificaciones == True:
        definir_ganadores(matriz_calificaciones,array_nombres)

    elif opcion == 8 and bandera_participantes == True and bandera_calificaciones == True:
        apellido_participante = input("Ingrese el apellido del participante que busca: ")
        if buscar_participante_por_apellido(apellido_participante,matriz_calificaciones, array_nombres) == False:
            print("NO SE ENCONTRO APELLIDO")

    elif opcion == 9 and bandera_participantes == True and bandera_calificaciones == True:
        print("---------------------------")
        print(f"Array desoredenado {array}")
        ordenar_array(array)
        print(f"Array oredenado {array}")
        print("---------------------------")
    elif opcion == 10:
        print("SALIENDO...")
        break
    else:
        print("-----------------------------------------------------------------------------------------------------")
        print(f"¡¡¡NO SE PUEDE ACCEDER A LA OPCION {opcion} SIN CARGAR LOS PARTICIPANTES Y SUS CALIFICACIONES!!! ")
        print("-----------------------------------------------------------------------------------------------------")
    input("Toque cualquier boton para continuar...")
    


