"""Modulo de funciones"""
import funciones_aux as f_aux

#Funcion paigs
def paigs(datos_arr, filas):
    """Funcion ImrimeDatos"""
    new_datos = datos_arr.copy()
    #Imprime los encabezados del .csv
    print(f"LA TABLA CONTIENE {len(new_datos[0])} COLUMNAS:\n")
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
    aux = []

    #Entra al while que va a recorrer todas las columnas
    while i_columna < len(new_datos[i_columna]):
        #Variables importantes
        aux = f_aux.datos_nuevos(new_datos=new_datos, i_columna=i_columna)
        print("\n")

        #Imprime el encabezado del dato
        print(f"---{new_datos[0][i_columna].upper()}---")
        #Imprime cuantos datos tiene el encabezado
        print(f"Hay {aux[2]} datos en total")
        #Imprime cuantos datos diferentes tiene el encabezado
        print(f"Hay {aux[0]} datos diferentes:")
        #Imprime: el dato, sus repeticiones y su porcentaje
        f_aux.ordenar(aux[1],columna=1, fin = aux[0] - 1)
        print()

        for iterator in aux[1]:
            if iterator[1] != 1 :
                if iterator[1] != 2:
                    print(f"{iterator[0]} -> {iterator[1]} -> "
                        f"{round(((iterator[1])*(100))/aux[2], 2)}%")


        #Valores que solo aparecen una/dos veces
        aparecen_dos = 0
        for iterator in aux[1]:
            if iterator[1] == 2:
                aparecen_dos += 1

        if aparecen_dos > 0:
            print(f"\nDatos  que  aparecen dos veces {round((2 * 100)/aux[2], 2)}%:", end = ' ')
            for iterator in aux[1]:
                if iterator[1] == 2:
                    print(f"{iterator[0]}", end = ', ')
            print()

        aparecen_una = 0
        for iterator in aux[1]:
            if iterator[1] == 1:
                aparecen_una += 1

        if aparecen_una > 0:
            print(f"\nDatos  que  aparecen una veces {round((1 * 100)/aux[2], 2)}%:", end = ' ')
            for iterator in aux[1]:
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
    f_aux.ordenar(new_datos, columna = 8, inicio = 1, fin = filas - 1)

    aux = f_aux.datos_nuevos(new_datos=new_datos, i_columna= 8)

    f_aux.ordenar(aux[1], columna = 1, inicio = 0, fin = len(aux[1]) - 1)

    print("¿ QUE MUNICIPIOS TIENEN MAS PAIGS?\n")
    for iterator in aux[1]:
        if iterator[1] != 1 :
            if iterator[1] != 2:
                print(f"{iterator[0]} -> {iterator[1]} -> "
                      f"{round(((iterator[1])*(100))/(aux[2]), 2)}%")

#Valores que solo aparecen una/dos veces
    print(f"\nDatos  que  aparecen dos veces {round((2 * 100)/aux[2], 2)}%:", end = ' ')
    for iterator in aux[1]:
        if iterator[1] == 2:
            print(f"{iterator[0]}", end = ', ')
    print()

    print(f"Datos  que solo aparecen una vez {round(100/aux[2], 2)}%:", end = ' ')
    for iterator in aux[1]:
        if iterator[1] == 1:
            print(f"{iterator[0]}", end = ', ')
    print()
    print(f"\nEntre los 3 estados mas grandes con PAIGs(Oaxaca, Chiapas y Veracruz"
               f" hay un total de: {aux[1][4][1] + aux[1][5][1] + aux[1][6][1]} PAIGS)"
               f"equivalente a un "
               f"{round(((aux[1][4][1] + aux[1] [5][1] + aux[1][6][1])*100)/aux[2], 2)}%")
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

    print("¿Que puntos se encuentran mas cerca del norte/sur/este/oeste?")
    #Se ordenan las filas en funcion de su columna 16
    f_aux.ordenar_float(new_dato, columna=16, inicio=1, fin = filas - 1)

    #Se imprimen resultados
    print(f"El punto que esta mas al norte es: {new_dato[1][0]}"
          f" Coordenadas: ({new_dato[1][16]}, {new_dato[1][17]})\t{new_dato[1][8]}")
    print(f"El punto que esta mas al sur es: {new_dato[filas - 1][0]}"
          f" Coordenadas: ({new_dato[filas - 1][16]}, {new_dato[filas - 1][17]})"
          f"\t{new_dato[filas - 1][8]}")

    #Se ordenan las filas en funcion de su columna 16
    f_aux.ordenar_float(new_dato, columna=17, inicio=1, fin = filas - 1)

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

    print("¿Existen ubicaciones fisicas repetidas?")

    #Se ordenan las filas en funcion de su latitud
    f_aux.ordenar_float(new_datos, columna=col_latitud, inicio=1, fin = len(new_datos) - 1)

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
    # mismo_punto = False

    print("¿Existen identificadores de puntos con mas de un ESN(Numero de serie electronico)?")
    new_datos = datos_arr.copy()

    #Se ordena new_datos en funcion de sus id_puntos
    f_aux.ordenar(new_datos,columna=col_idpunto, inicio=1, fin=len(new_datos) - 1)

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

def dominancia_x_tipo(datos_arr):
    """Que tipo de señales dominan en que estados"""
    #Variables importantes
    new_datos = datos_arr.copy()
    aux = f_aux.datos_nuevos(new_datos=new_datos, i_columna=6)
    tipos = []

    print("¿Que tipo de señales de internet dominan que estados?")

    #Se almacenan los tipo de señal
    for iterator in aux[1]:
        tipos.append(iterator[0])

    for iterator in tipos:
        aux = f_aux.datos_nuevos_condicion(new_datos=new_datos, i_columna=8,
                                     col_condicion=6,condicion=iterator)
        f_aux.ordenar(aux, columna=1,fin=len(aux) - 1)
        print(f"El tipo de internet {iterator} domina mas en el estado: {aux[0][0]}"
              f" con {aux[0][1]} PAIGs")
    print("----------------------------------------------------")

def no_operando(datos_arr):
    """Que entidad, region o tipo de inmueble presentan mas puntos no operando"""
    print("¿Que entidad, region o tipo de inmueble presentan mas puntos no operando?")
    print()
    #Variables importantes
    new_datos = datos_arr.copy()
    col_region = 7
    col_entidad = 8
    col_tipo_inm = 12
    col_status = 3
    col_estudiadas = (col_region, col_entidad, col_tipo_inm)

    for iterator in col_estudiadas:
        aux = f_aux.datos_nuevos_condicion(new_datos=new_datos, i_columna=iterator,
                                 col_condicion= col_status, condicion= "No Operando")
        f_aux.ordenar(datos_arr=aux, columna=1,fin = len(aux) - 1)
        print(f"El/La {new_datos[0][iterator]} con mas puntos en estado 'NO OPERANDO' son: ")
        for iterator2 in aux:
            print(f"{iterator2[0]} reporto {iterator2[1]} puntos")
        print()
    print("----------------------------------------------------")

def provedor_eficiencia(datos_arr):
    """Que porcentaje de PAIGs por probvedor operan correctamente"""
    #Variables importantes
    new_datos = datos_arr.copy()
    col_proveedor = 5
    col_status = 3

    print("¿Que diferencia de operatividad tienen los proovedores?")
    aux  = f_aux.datos_nuevos_condicion(new_datos=new_datos, i_columna=col_proveedor,
                                 col_condicion=col_status, condicion="Operando")
    for iterator in aux:
        pts_proovedor = f_aux.datos_nuevos_condicion(new_datos=new_datos,
                                                     i_columna=col_proveedor,
                                                     col_condicion=col_proveedor,
                                                     condicion=iterator[0])
        print(f"El provedor {iterator[0]} tiene {iterator[1]} PAIGs funcionando correctamente\t"
              f"{round((iterator[1] * 100) / pts_proovedor[0][1], 2)}%")
    print("----------------------------------------------------")

def reparticion_inactivos(datos_arr):
    """En donde hay mas puntos inactivos"""
    #Variables importantes
    col_status = 3
    col_entidad = 8
    new_datos = datos_arr.copy()
    print("¿En donde hay mas puntos inactivos?")
    aux = f_aux.datos_nuevos_condicion(new_datos=new_datos, i_columna=col_entidad,
                                 col_condicion=col_status, condicion="No Operando")
    f_aux.ordenar_float(datos_arr=aux, columna=1, fin = len(aux) - 1)

    for iterator in aux:
        print(f"En {iterator[0]} hay {iterator[1]} puntos inactivos")
    print("----------------------------------------------------")
