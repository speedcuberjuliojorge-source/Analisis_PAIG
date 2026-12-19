"""Analisis de PAIG_ENE_2026.csv"""
#Imports necesarios
import csv
import funciones as fun

### MAIN SCRIPT ###
#Variables importantes
datos = []
filas = 0


#Apertura de archivo .csv
with open("/home/julio_cubes/Documentos/investigacionAnalisisDatos/paigEne2026/PAIG_ENE_2026.csv"
          , mode ='r', encoding="utf-8", newline='') as documento:

    #Creacion de un lector
    lector = csv.reader(documento, delimiter= ',')

    #Guardar datos en datos[] en frorma de lista de listas
    for i in lector:
        datos.append(i)
        filas+=1

#realiza los analisis
fun.paigs(datos, filas)
fun.analisis_columnas(datos)
fun.max_min(datos, filas)
fun.tecnologia_x_provedor(datos, filas)
fun.geo_y_concentracion(datos, filas)
fun.ubicaciones_fisicas(datos, filas)
fun.puntos_multi_esn(datos, filas)
fun.dominancia_x_tipo(datos)
fun.no_operando(datos)
fun.provedor_eficiencia(datos)
fun.reparticion_inactivos(datos)
