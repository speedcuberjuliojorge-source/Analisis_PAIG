"""Modulo de funciones"""

#Funcion paigs
def paigs(datos_arr, filas):
    """Funcion ImrimeDatos"""
    new_datos = datos_arr.copy()
    #Imprime los encabezados del .csv
    print(f"LA TABLA CONTIENE {len(new_datos[0])} DATOS:\n")
    for iterator in (new_datos[0]):
        print(f"{iterator}", end = ', ')

    #Imprime los datos mas relevantes de los PIAGS
    print(f"\n\nLA TABLA CONTIENE {filas-1} PAIGS\n")
    print(f"{"Punto de acceso a Internet gratuito":<25}"
          f"{"Numero electronico de serie":>35}"
          f"{"Latitud":>18}"
          f"{"Longitud":>18}")

    for iterator  in range (1, len(new_datos)):
        print(f"\t{new_datos[iterator][0]:<35}\t{new_datos[iterator][1]:<24}"
              f"\t{new_datos[iterator][16]:<15}\t{new_datos[iterator][17]}", end = '\n')

    print("--------------------------------------------------------------------")

#Funcion i_analisis_columnas
def analisis_columnas(datos_arr):
    """Analisa las columnas de las tablas"""
    new_datos = datos_arr.copy()
    print("ANALISIS POR ENCABEZADOS")

    #Variables internas importantes
    i_columna = 3

    #Entra al while que va a recorrer todas las columnas
    while i_columna < len(new_datos[i_columna]):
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
        print("\n")

        #Imprime el encabezado del dato
        print(f"---{new_datos[0][i_columna].upper()}---")
        #Imprime cuantos datos tiene el encabezado
        print(f"Hay {total_datos} datos en total")
        #Imprime cuantos datos diferentes tiene el encabezado
        print(f"Hay {datos_diferentes} datos diferentes:")
        #Imprime: el dato, sus repeticiones y su porcentaje
        ordenar(datos_dif_arr,columna=1, fin = len(datos_dif_arr) - 1)
        print()
        for iterator in datos_dif_arr:
            if iterator[1] != 1 :
                if iterator[1] != 2:
                    print(f"{iterator[0]} -> {iterator[1]} -> "
                        f"{round(((iterator[1])*(100))/total_datos, 2)}%")
        #Valores que solo aparecen una/dos veces
        print(f"\nDatos  que  aparecen dos veces {round((2 * 100)/total_datos, 2)}%:", end = ' ')
        for iterator in datos_dif_arr:
            if iterator[1] == 2:
                print(f"{iterator[0]}", end = ', ')
        print()

        print(f"Datos  que solo aparecen una vez {round(100/total_datos, 2)}%:", end = ' ')
        for iterator in datos_dif_arr:
            if iterator[1] == 1:
                print(f"{iterator[0]}", end = ', ')
        print()

        i_columna += 1
    print("----------------------------------------------------")

#Funcion i_max_min
def max_min(datos_arr, filas):
    """ Imprime los estados con mas y menos PAIGS"""
    #Variables importantes
    new_datos = datos_arr.copy()
    edos = []
    total_paigs = 0
    ordenar(new_datos, columna = 8, inicio = 1, fin = filas - 1)

    indice_edos = 0
    edos.append([new_datos[1][8], 1])
    total_paigs += 1
    for iterator in range (2, filas):
        if not new_datos[iterator][8] == new_datos[iterator-1][8]:
            edos.append([new_datos[iterator][8], 1])
            total_paigs += 1
            indice_edos += 1
        else:
            edos[indice_edos][1] = edos[indice_edos][1] + 1
            total_paigs += 1

    ordenar(edos, columna = 1, inicio = 0, fin = len(edos) - 1)

    print("MUNICIPIOS CON MAS PAIGS\n")
    for iterator in edos:
        if iterator[1] != 1 :
            if iterator[1] != 2:
                print(f"{iterator[0]} -> {iterator[1]} -> "
                      f"{round(((iterator[1])*(100))/(total_paigs), 2)}%")

#Valores que solo aparecen una/dos veces
    print(f"\nDatos  que  aparecen dos veces {round((2 * 100)/total_paigs, 2)}%:", end = ' ')
    for iterator in edos:
        if iterator[1] == 2:
            print(f"{iterator[0]}", end = ', ')
    print()

    print(f"Datos  que solo aparecen una vez {round(100/total_paigs, 2)}%:", end = ' ')
    for iterator in edos:
        if iterator[1] == 1:
            print(f"{iterator[0]}", end = ', ')
    print()
    print(f"\nEntre los 3 estados mas grandes con PAIGs(Oaxaca, Chiapas y Veracruz"
           f" hay un total de: {edos[4][1] + edos [5][1] + edos[6][1]} PAIGS)"
           f"equivalente a un "
           f"{round(((edos[4][1] + edos [5][1] + edos[6][1])*100)/total_paigs, 2)}%")
    print("----------------------------------------------------")

#Funcion tecnologia_x_provedor
def tecnologia_x_provedor(datos_arr, filas):
    """Determina que tipo de tecnologia brinda cada proveedor"""
    #VAriables utiles
    new_datos = datos_arr.copy()
    prov_tipo = []
    col_serv = 5
    col_tipo = 6
    #Hace el recorrido de todos los valores posibles en new_datos[][]
    for iterator in range (1, filas):
        agregar_tipo = True
        agregar_prov = True
        #Si es el primer valor, lo agrega de inmediato
        if  len(prov_tipo) == 0:
            #Agrega una lista de 2d[Provedor][Tipos]
            prov_tipo.append([new_datos[iterator][col_serv], [new_datos[iterator][col_tipo]]])
            agregar_prov = False
        #Si no es el primer valor entra al else
        else:
            #Recorre los datos diferentes ya guardados y determina si el dato es
            #nuevo o repetido
            for x in prov_tipo:
                #Si el provedor es igual a prov_tipo[][0]
                if x[0] == new_datos[iterator][col_serv]:
                    agregar_prov = False
                    for aux in x[1]:
                        #Si el tipo se repite en prov_tipo[][1]
                        if aux == new_datos[iterator][col_tipo]:
                            agregar_tipo = False
                            break
                    #Si se determino que se debe agregar el tipo
                    if agregar_tipo:
                        x[1].append(new_datos[iterator][col_tipo])
            #Si es nuevo dato, lo agrega a datos_dif_arr con repeticion = 1
            if agregar_prov:
                prov_tipo.append([new_datos[iterator][col_serv],
                                    [new_datos[iterator][col_tipo]]])

    #Imprime resultados
    print("¿QUE PROOVEDORES BRINDAN QUE TIPO DE SEÑAL?")
    for it in prov_tipo:
        print(f"{it[0]} -> {it[1]}")


    print("----------------------------------------------------")

#Funcion geo_y_concentracion()
def geo_y_concentracion(datos_arr, filas):
    """Responde preguntas sobre geograafia y la concentracion territorial"""
    new_dato = datos_arr.copy()

    #Se ordenan las filas en funcion de su columna 16
    ordenar_float(new_dato, columna=16, inicio=1, fin = filas - 1)

    #Se imprimen resultados
    print(f"El punto que esta mas al norte es: {new_dato[1][0]}"
          f" Coordenadas: ({new_dato[1][16]}, {new_dato[1][17]})\t{new_dato[1][8]}")
    print(f"El punto que esta mas al sur es: {new_dato[filas - 1][0]}"
          f" Coordenadas: ({new_dato[filas - 1][16]}, {new_dato[filas - 1][17]})"
          f"\t{new_dato[filas - 1][8]}")

    #Se ordenan las filas en funcion de su columna 16
    ordenar_float(new_dato, columna=17, inicio=1, fin = filas - 1)

    #Se imprimen resultados
    print(f"El punto que esta mas al este es: {new_dato[1][0]}"
          f" Coordenadas: ({new_dato[1][16]}, {new_dato[1][17]})\t{new_dato[1][8]}")
    print(f"El punto que esta mas al oeste es: {new_dato[filas - 1][0]}"
          f" Coordenadas: ({new_dato[filas - 1][16]}, {new_dato[filas - 1][17]})"
          f"\t{new_dato[filas - 1][8]}")

    print("----------------------------------------------------")


#Funcione ubicaciones_fisicas()
def ubicaciones_fisicas(datos_arr, filas):
    """Existen ubicaciones físicas repetidas"""
    #Variables importantes
    col_latitud = 16
    col_longitud = 17
    new_datos = datos_arr.copy()

    print("Existen ubicaciones fisicas repetidas?")

    #Se ordenan las filas en funcion de su latitud
    ordenar_float(new_datos, columna=col_latitud, inicio=1, fin = len(new_datos) - 1)

    #Los datos repetidos se inician en 1
    datos_rep = 1
    #Se recorre new_datos
    for it in range (1, filas - 1):
        #Si la longitud y altitud de la columna actual es igual a las de la columna siguiente, 
        #aumentar la cantidad de numeros repetidos  
        if (new_datos[it][col_latitud] == new_datos[it + 1][col_latitud]
            and new_datos[it][col_longitud] == new_datos[it + 1][col_longitud]):
            datos_rep += 1

        #Si ya no se repiten mas las coordenadas, se imprime cuantas veces se repititeron
        elif not(new_datos[it][col_latitud] == new_datos[it + 1][col_latitud]
            and new_datos[it][col_longitud] == new_datos[it + 1][col_longitud]) and datos_rep > 1:
            print(f"Las coordenadas ({new_datos[it][col_latitud]},"
                  f"{new_datos[it][col_longitud]}) se repiten {datos_rep} veces")
            datos_rep = 1

    print("----------------------------------------------------")

#Funcion puntos_multi_esn()
def puntos_multi_esn(datos_arr, filas):
    """Existen identificadores de puntos con mas de un ESN(Numero de serie electronico)"""
    #Variables importantes
    col_idpunto = 2
    col_esn = 1
    mismo_punto = False

    print("Existen identificadores de puntos con mas de un ESN(Numero de serie electronico)?")
    new_datos = datos_arr.copy()

    #Se ordena new_datos en funcion de sus id_puntos
    ordenar(new_datos,columna=col_idpunto, inicio=1, fin=len(new_datos) - 1)

    #Se recorre new_datos
    for iterator in range(1, filas - 1):
        #Si el dato actaul es el mismo que el anterior o el siguiente
        if ((new_datos[iterator][col_idpunto] == new_datos[iterator + 1][col_idpunto]) or
        (new_datos[iterator][col_idpunto] == new_datos[iterator - 1][col_idpunto])):
            #Y mientras que mismo_punto sea falso
            if mismo_punto is False:
                #Se imprimen los encabezados e info sobre el id_punto
                print()
                print(f"Identificador del punto: {new_datos[iterator][col_idpunto]}")
            #Se imprimen los ESN y mismo_punto se vuelve True
            print(f"\tESN: {new_datos[iterator][col_esn]}")
            mismo_punto = True
        #Si el dato actual NO es el mismo que el anterior o el siguiente
        #mismo_punto se convierte a False
        else:
            mismo_punto = False
    print("----------------------------------------------------")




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
