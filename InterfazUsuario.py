from email.errors import InvalidMultipartContentTransferEncodingDefect
from tkinter.tix import ExFileSelectBox
from traceback import print_tb


unJugador = None
opcion1 = 0
opcion2 = 0
opcion3 = 0
print("-----------------------------------------")
print("Programa para clasificación de aspirantes")
print("Union Magdalena")
print("-------------------------------------------")
mostrarMenú = True
while mostrarMenú:
    print("----------------")
    print("Menú de opciones")
    print("----------------")
    print("1 - Registrar un Jugador")
    print("2 - Ingresar datos de la prueba en cancha")
    print("3 - Prueba de Pinolas")
    if opcion1 ==1 and opcion2 == 1 and opcion3 == 1:
        print("4 - Calcular puntería")
        print("5 - Calcular efectividad")
        print("6 - Calcular proyección")
        print("7 - Resultados del jugador")
    print("0 - Salir del programa")
    opción = None
    pedirOpción = True
    while pedirOpción:
        opción = input("Digite la opción deseada: ")
        if opción in ["0","1", "2", "3", "4", "5", "6","7"]:
            pedirOpción = False
        else:
            print("ERROR: La opción digitada no es correcta")
            pedirOpción = True
    if opción == "1":

        print("-----------------------")
        print("Registrar un jugador")
        print("-----------------------")
        print("Digite los siguientes datos del jugador:")

        nombreJugador = input("Nombre completo: ")

        añoNacimiento = None
        pedirAñoNacimiento = True
        while pedirAñoNacimiento:
            añoNacimientoDigitado = input("Año de nacimiento: ")
            if funcionesGenerales.verificarSiEsEntero(añoNacimientoDigitado):
                añoNacimiento = int(añoNacimientoDigitado)
                if 1900 <= añoNacimiento <= 2022:
                    pedirAñoNacimiento = False
                else:
                    print("ERROR: El año digitado está fuera del rango")
            else:
                print("ERROR: No digitó un número entero")
       
        mesNacimiento = None
        pedirMesNacimiento = True
        while pedirMesNacimiento:
            mesNacimientoDigitado = input("Mes de nacimiento: ")
            if funcionesGenerales.verificarSiEsEntero(mesNacimientoDigitado):
                mesNacimiento = int(mesNacimientoDigitado)
                if 1 <= mesNacimiento <= 12:
                    pedirMesNacimiento = False
                else:
                    print("ERROR: El mes digitado está fuera del rango")
            else:
                print("ERROR: No digitó un número entero")

        díaNacimiento = None
        pedirDíaNacimiento = True
        while pedirDíaNacimiento:
            díaNacimientoDigitado = input("Día de nacimiento: ")
            if funcionesGenerales.verificarSiEsEntero(díaNacimientoDigitado):
                díaNacimiento = int(díaNacimientoDigitado)
                if mesNacimiento in [1,3,5,7,8,10,12] and (1 <= díaNacimiento <= 31):
                    pedirDíaNacimiento = False
                elif mesNacimiento in [4,6,9,11] and (1 <= díaNacimiento <= 30):
                    pedirDíaNacimiento = False
                elif mesNacimiento == 2 and (1 <= díaNacimiento <= 28):
                    pedirDíaNacimiento = False
                else:
                    print("ERROR: El día digitado está por fuera del rango para el mes", mesNacimiento)
            else:
                print("ERROR: No digitó un número entero")
        unJugador = Aspirante(nombreJugador,añoNacimiento,mesNacimiento,díaNacimiento)
        opcion1 = 1
        opcion2 = 0
        opcion3 = 0
        print("El jugador", unJugador.nombre, "ha sido registrado con éxito, ahora utilice la opcion 2 para registrar los datos de la prueba")
   
    elif opción == "2":
        if opcion1 == 1:
            print("-------------------------------")
            print("A continuacion se registraran los resultados de la prueba en la cancha de ",unJugador.nombre)
            tipoAcción = None
            minutoIngresado = None
            minutoAcción = None
            pedirDatos = True
            while pedirDatos:
                print("----------------")
                print("Acción a ingresar")
                print("----------------")
                print("1 - Disparo fallido")
                print("2 - Disparo a puerta")
                print("3 - Gol")
                print("0 - Fin del Partido")
                
                while pedirOpción:
                    opciónAcción = input("Digite la opción deseada: ")
                    if opciónAcción in ["0","1", "2", "3"]:
                        pedirOpción = False
                    else:
                        print("ERROR: La opción digitada no es correcta")
                        pedirOpción = True
                if opciónAcción == "1" or opciónAcción == "2" or opciónAcción == "3":
                    if opciónAcción == "1":
                        tipoAcción=1 
                    elif opciónAcción == "2":
                        tipoAcción=2
                    elif opciónAcción == "3":
                        tipoAcción=3
                    pedirMinuto = True
                    while pedirMinuto:
                        minutoIngresado = input("Ingrese el minuto de la acción: ")
                        if funcionesGenerales.verificarSiEsEntero(minutoIngresado):
                            minutoAcción = int(minutoIngresado)
                            if 1 <= minutoAcción <= 100:
                                pedirMinuto = False
                            else:
                                print("ERROR: El minuto digitado está fuera del rango")
                        else:
                            print("ERROR: No digitó un número entero")
                    unJugador.RegistrarAcciónMonitoreada(minutoAcción, tipoAcción)
                elif opciónAcción == "0":
                    pedirDatos = False
        opcion2 = 1
        print("La prueba en cancha de ", unJugador.nombre, "ha sido registrada con éxito, ahora utilice la opcion 3 para registrar las pinolas")
                
    elif opción == "3" and opcion1 ==1 and opcion2 == 1:
        print("-------------------------------")
        print("A continuacion se registraran los resultados de intentos de pinolas de ",unJugador.nombre)
        intentos = 9
        for indiceIntentos in range (0, intentos):
            pedirPinolas = True
            while pedirPinolas:
                print("Ingrese las del intento ", indiceIntentos + 1, ":") 
                cantidadPinolas = input()
                if funcionesGenerales.verificarSiEsEntero(cantidadPinolas):
                    unJugador.RegistrarPinolas(indiceIntentos,cantidadPinolas)
                    pedirPinolas = False
                else:
                     print("ERROR: No digitó un número entero")               
        opcion3 = 1
        print("La prueba de pinolas de ", unJugador.nombre, "ha sido registrada con éxito, ahora podra visualizar los resultados")
    
    elif opción == "4" and opcion1 ==1 and opcion2 == 1:
        print("-------------------------------")
        print("Jugador: ",unJugador.nombre)
        print("Puntería =>", round(unJugador.CalcularPuntería()))

    elif opción == "5" and opcion1 ==1 and opcion2 == 1:
        print("-------------------------------")
        print("Jugador: ",unJugador.nombre)
        print("Efectividad =>", round(unJugador.CalcularEfectividad()))

    elif opción == "6" and opcion1 ==1 and opcion2 == 1:
        print("-------------------------------")
        print("Jugador: ",unJugador.nombre)
        print("La proyección de goles esperada en los primeros cuatro meses es =>", round(unJugador.calcularGolesEsperados()))

    elif opción == "7" and opcion1 ==1 and opcion2 == 1:
        print("-------------------------------")
        print("Jugador: ",unJugador.nombre)
        print("Edad:    ",unJugador.CalcularEdad())
        print("Pertenece a la categoria ",unJugador.DeterminarCategoría())
        print("El tiempo promedio entre cada acción es de: ", unJugador.calcularTiempoPromedio(),"minutos")
        print("Puntería =>", round(unJugador.CalcularPuntería()))
        print("Efectividad =>", round(unJugador.CalcularEfectividad()))
        if unJugador.EsAceptado():
            aprobo = "Si"
        else:
            aprobo = "No"
        print("¿Supera la prueba de puntería y efectividad? => ",aprobo)
        print("La proyección de goles esperada en los primeros cinco meses es =>", round(unJugador.calcularGolesEsperados()))
        print("Para la prueba de pinolas a continuación se mostrara el resultado")
        print(unJugador.intentosPinolas)
        print("Realizo un total de : ",unJugador.CalcularTotalPinolas())
        print("El promedio de pinolas fue de :",unJugador.CalcucarPromedioPinolas())
        print("El peor intento fue :",unJugador.IdentificarPeorIntento())
        print("El mejor intento fue :",unJugador.IdentificarMejorIntento())
        if unJugador.DeterminarResultado():
            print("El aspirante pasa a la siguiente etapa")
        else:
            print("El aspirante no pasa a la siguiente etapa")
        
    elif opción == "0":
        mostrarMenú = False
print("-------------------------------")
print("Fin de la ejecución del programa")
print("¡Hasta pronto!")
print("--------------------------------")