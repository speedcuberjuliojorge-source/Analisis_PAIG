"""Analisis de PAIG_ENE_2026.csv"""

#Imports necesarios
import csv

#Funcion i_datos
def i_metadatos():
    """Funcion ImrimeDatos"""

    print(f"LA TABLA CONTIENE {len(datos[0])} DATOS:")
    for iterator in (datos[0]):
        print(f"{iterator}", end = ', ')

    print(f"\n\nLA TABLA CONTIENE {filas} PAIGS")
    for iterator  in range (1, len(datos)):
        print(f"{datos[iterator][0]}", end = ', ')

#Funcion i_analisis_columnas
def i_analisis_columnas():
    """Analisa las columnas de las tablas"""
    #Variables internas importantes
    i_columna = 3
    datos_diferentes = 0
    datos_dif_arr = []

    #Hace el recorrido de todos los valores posibles en datos[][]
    for iterator in range (1, len(datos)):
        #Si es el primer valor, lo agrega de inmediato
        if  datos_diferentes == 0:
            datos_dif_arr.append(datos[iterator][i_columna])
            datos_diferentes += 1
            agregar_dato = False
        #Si no es el primer valor entra al else
        else:
            #Recorre los datos diferentes ya guardados y determina si el dato es
            #nuevo o repetido
            for x in datos_dif_arr:
                if x != datos[iterator][i_columna]:
                    agregar_dato = True
                else:
                    agregar_dato = False
                    break
        #Si es nuevo dato, lo agrega a datos_dif_arr
        if agregar_dato:
            datos_diferentes += 1
            datos_dif_arr.append(datos[iterator][i_columna])

    

    #Imprime cuantos datos diferentes hay
    print(f"Hay {datos_diferentes} datos diferentes:")
    for iterator in datos_dif_arr:
        print(iterator)


### MAIN ###
#Variables importantes
datos = []
filas = 0


#Apertura de archivo .csv
with open("PAIG_ENE_2026.csv"
          , mode ='r', encoding="utf-8", newline='') as documento:

    #Creacion de un lector
    lector = csv.reader(documento, delimiter= ',')

    #Guardar datos
    for i in lector:
        datos.append(i)
        filas+=1

#realiza los analisis
i_analisis_columnas()
