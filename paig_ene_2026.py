"""Analisis de PAIG_ENE_2026.csv"""

#Imports necesarios
import csv

#Funcion i_datos
def i_metadatos():
    """Funcion ImrimeDatos"""

    print(f"LA TABLA CONTIENE {len(datos[0])} DATOS:\n")
    for iterator in (datos[0]):
        print(f"{iterator}", end = ', ')

    print(f"\n\nLA TABLA CONTIENE {filas} PAIGS\n")
    for iterator  in range (1, len(datos)):
        print(f"{datos[iterator][0]}", end = ', ')

    print("----------------------------------------------------")


#Funcion i_analisis_columnas
def i_analisis_columnas():
    """Analisa las columnas de las tablas"""
    #Variables internas importantes
    print("ANALISIS POR ENCABEZADOS")
    i_columna = 0
    while i_columna < len(datos[0]):
        datos_diferentes = 0
        datos_dif_arr = []
        total_datos = 0
        #Hace el recorrido de todos los valores posibles en datos[][]
        for iterator in range (1, len(datos)):
            #Si es el primer valor, lo agrega de inmediato
            if  datos_diferentes == 0:
                #Agrega una lista de 2d[Dato][repeticiones]
                datos_dif_arr.append([datos[iterator][i_columna], 1])
                datos_diferentes += 1
                total_datos += 1
                agregar_dato = False
            #Si no es el primer valor entra al else
            else:
                #Recorre los datos diferentes ya guardados y determina si el dato es
                #nuevo o repetido
                for x in datos_dif_arr:
                    if x[0] != datos[iterator][i_columna]:
                        agregar_dato = True
                    else:
                        agregar_dato = False
                        break
                #Si es nuevo dato, lo agrega a datos_dif_arr con repeticion = 1
                if agregar_dato:
                    datos_diferentes += 1
                    datos_dif_arr.append([datos[iterator][i_columna], 1])
                    total_datos += 1
                #Si el dato es repetido
                else:
                    for x in datos_dif_arr:
                        #Le agrega una repeticion mas
                        if datos[iterator][i_columna] == x[0]:
                            x[1] += 1
                            total_datos += 1
                            break
        print("\n")


        #Imprime cuantos datos diferentes hay
        print(f"{datos[0][i_columna]}")
        print(f"Hay {total_datos} datos en total")
        print(f"Hay {datos_diferentes} datos diferentes:\n")
        for iterator in datos_dif_arr:
            print(f"{iterator[0]} -> {iterator[1]} -> "
                  f"{round(((iterator[1])*(100))/total_datos, 2)}%")
        i_columna += 1
    print("----------------------------------------------------")



#Funcion i_max_min
def i_max_min():
    """ Imprime los estados con mas y menos PAIGS"""
    #Variables importantes
    edos = []
    total_paigs = 0
    for _ in range (1, filas - 1):
        for valor in range (1, filas - 1):
            if datos[valor][8] > datos[valor+1][8]:
                datos[valor], datos[valor+1] = datos[valor+1], datos[valor]

    indice_edos = 0
    edos.append([datos[1][8], 1])
    total_paigs += 1
    for iterator in range (2, filas):
        if not datos[iterator][8] == datos[iterator-1][8]:
            edos.append([datos[iterator][8], 1])
            total_paigs += 1
            indice_edos += 1
        else:
            edos[indice_edos][1] = edos[indice_edos][1] + 1
            total_paigs += 1

    longi_edos = len(edos)
    for _ in range (longi_edos - 1):
        for valor in range (longi_edos - 1):
            if edos[valor][1] < edos[valor + 1][1]:
                edos[valor], edos[valor+1] = edos[valor+1], edos[valor]

    print("MUNICIPIOS CON MAS PAIGS\n")
    for iterator in edos:
        print(f"{iterator[0]} -> {iterator[1]} -> {round(((iterator[1])*(100))/(total_paigs), 2)}")
    print(f"\nEntre los 3 estados mas grandes(Oaxaca, Chiapas y Veracruz"
           f"hay un total de: {edos[4][1] + edos [5][1] + edos[6][1]} PAIGS)"
           f"equivalente a un "
           f"{round(((edos[4][1] + edos [5][1] + edos[6][1])*100)/total_paigs, 2)}%")
    print("----------------------------------------------------")


### MAIN ###
#Variables importantes
datos = []
filas = 0


#Apertura de archivo .csv
with open("/home/julio_cubes/Documentos/investigacionAnalisisDatos/paigEne2026/PAIG_ENE_2026.csv"
          , mode ='r', encoding="utf-8", newline='') as documento:

    #Creacion de un lector
    lector = csv.reader(documento, delimiter= ',')

    #Guardar datos
    for i in lector:
        datos.append(i)
        filas+=1

#realiza los analisis
i_metadatos()
i_analisis_columnas()
i_max_min()

for i in datos:
    print(i, sep = '\n\n', end = '\n\n')