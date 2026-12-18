"""Funciones auxiliares para funciones.py"""

#Funcion burbujazo
def ordenar(datos_arr, columna = 0, inicio = 0, fin = 0):
    """Ordena un conjunto de datos 2d"""
    for _ in range (inicio, fin):
        for valor in range (inicio, fin):
            if datos_arr[valor][columna] < datos_arr[valor + 1][columna]:
                datos_arr[valor], datos_arr[valor+1] = datos_arr[valor+1], datos_arr[valor]

#FUncion burbujazo float
def ordenar_float(datos_arr, columna = 0, inicio = 0, fin = 0):
    """Ordena un conjunto de datos 2d"""
    for _ in range (inicio, fin):
        for valor in range (inicio, fin):
            if float (datos_arr[valor][columna]) < float(datos_arr[valor + 1][columna]):
                datos_arr[valor], datos_arr[valor+1] = datos_arr[valor+1], datos_arr[valor]


def datos_nuevos(new_datos, i_columna):
    """Esta funcion auxiliar detecta que datos aparceen en el arreglo dado y cuantas
    veces se repite ese dato"""
    #Entra al while que va a recorrer todas las columnas
    #Variables importantes
    datos_diferentes = 0
    datos_dif_arr = []
    total_datos = 0
    #Hace el recorrido de todos los valores posibles en datos[][]
    for iterator in range (1, len(new_datos)):
        #Si es el primer valor, lo agrega de inmediato
        if  datos_diferentes == 0:
            #Agrega una lista de 2d[Dato][repeticiones]
            datos_dif_arr.append([new_datos[iterator][i_columna], 1])
            datos_diferentes += 1
            total_datos += 1
            agregar_dato = False
        #Si no es el primer valor entra al else
        else:
            #Recorre los datos diferentes ya guardados y determina si el dato es
            #nuevo o repetido
            for x in datos_dif_arr:
                if x[0] != new_datos[iterator][i_columna]:
                    agregar_dato = True
                else:
                    agregar_dato = False
                    break
            #Si es nuevo dato, lo agrega a datos_dif_arr con repeticion = 1
            if agregar_dato:
                datos_diferentes += 1
                datos_dif_arr.append([new_datos[iterator][i_columna], 1])
                total_datos += 1
            #Si el dato es repetido
            else:
                for x in datos_dif_arr:
                    #Le agrega una repeticion mas
                    if new_datos[iterator][i_columna] == x[0]:
                        x[1] += 1
                        total_datos += 1
                        break
    return [datos_diferentes, datos_dif_arr, total_datos]

def datos_nuevos_condicion(new_datos, i_columna, col_condicion, condicion):
    """Esta funcion auxiliar detecta que datos aparceen en el arreglo dado y cuantas
    veces se repite ese dato con una condicion especifica"""
    #Entra al while que va a recorrer todas las columnas
    #Variables importantes
    datos_diferentes = 0
    datos_dif_arr = []
    total_datos = 0
    #Hace el recorrido de todos los valores posibles en datos[][]
    for iterator in range (1, len(new_datos)):
        #######################
        #Si es el primer valor, lo agrega de inmediato
        if  datos_diferentes == 0 and new_datos[iterator][col_condicion] == condicion:
            #Agrega una lista de 2d[Dato][repeticiones]
            datos_dif_arr.append([new_datos[iterator][i_columna], 1])
            datos_diferentes += 1
            total_datos += 1
            agregar_dato = False
        #Si no es el primer valor entra al else
        elif  new_datos[iterator][col_condicion] == condicion:
            #Recorre los datos diferentes ya guardados y determina si el dato es
            #nuevo o repetido
            for x in datos_dif_arr:
                if (x[0] != new_datos[iterator][i_columna]
                and new_datos[iterator][col_condicion] == condicion):
                    agregar_dato = True
                else:
                    agregar_dato = False
                    break
            #Si es nuevo dato, lo agrega a datos_dif_arr con repeticion = 1
            if agregar_dato:
                datos_diferentes += 1
                datos_dif_arr.append([new_datos[iterator][i_columna], 1])
                total_datos += 1
            #Si el dato es repetido
            else:
                for x in datos_dif_arr:
                    #Le agrega una repeticion mas
                    if (new_datos[iterator][i_columna] == x[0]
                    and new_datos[iterator][col_condicion] == condicion):
                        x[1] += 1
                        total_datos += 1
                        break
        #######################
    return datos_dif_arr
