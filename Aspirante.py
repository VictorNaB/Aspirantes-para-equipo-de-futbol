from datetime import datetime
from select import select
from datetime import date, datetime
import numpy as np

class Aspirante:

    hoy = date.today()
    año = hoy.year
    mes = hoy.month
    dia = hoy.day
    
    def __init__(self, nombre, añoNacimiento, mesNacimiento, díaNacimiento):
        self.nombre = nombre
        self.añoNacimiento = añoNacimiento
        self.mesNacimiento = mesNacimiento
        self.díaNacimiento = díaNacimiento
        self.intentosPinolas = np.zeros(9)
        self.DisparosFallidos = []
        self.DisparosPuerta = []
        self.DisparosGoles = []
        self.acciones = []

    def RegistrarAcciónMonitoreada(self, minuto, tipoAcción):
        if tipoAcción == 1:
            self.DisparosFallidos.append(minuto)
        elif tipoAcción == 2:
            self.DisparosPuerta.append(minuto)
        elif tipoAcción == 3:
            self.DisparosGoles.append(minuto)
        self.acciones.append(minuto)
    
    def CalcularPuntería(self):
        numerador = len(self.DisparosPuerta) + len(self.DisparosGoles)
        denominador = len(self.DisparosFallidos) + len(self.DisparosPuerta) + len(self.DisparosGoles)
        if numerador == 0 or denominador == 0:
            puntería = 0
        else:
            puntería = (numerador / denominador) * 100
        return puntería

    def CalcularEfectividad(self):
        numerador = len(self.DisparosGoles)
        denominador = len(self.DisparosFallidos) + len(self.DisparosPuerta) + len(self.DisparosGoles)
        if numerador == 0 or denominador == 0:
            efectividad = 0
        else:
            efectividad = (numerador/denominador) * 100
        return efectividad

    def EsAceptado(self):
        puntería = self.CalcularPuntería()
        efectividad = self.CalcularEfectividad()
        resultado = None
        if ((efectividad > 50 or puntería >= 80) or 
           ((efectividad >= 20 and efectividad <= 50) and
            (puntería >= 50 and puntería < 80))):
            resultado = True
        else:
            resultado = False
        return resultado
    
    def calcularGolesEsperados(self):
        golesPrimerMes = len(self.DisparosGoles) * 4
        golesMesActual = golesPrimerMes
        golesEsperados = 0
        for mes in range(5):
            golesEsperados += golesMesActual
            golesMesActual = ((golesMesActual * 0.9) + golesPrimerMes) / 2
        return round(golesEsperados)

    def calcularTiempoPromedio(self):
        cantidad = len(self.acciones)
        mayor =  self.acciones[0]
        for i in self.acciones:
            if mayor < i:
                mayor = i
        return round(mayor / cantidad)

    def CalcularEdad(self):
        edad = None
        if self.mes >= self.mesNacimiento and self.dia >= self.díaNacimiento:
            edad = self.año - self.añoNacimiento
        else:
            edad = (self.año - self.añoNacimiento ) - 1
        return edad

    def DeterminarCategoría(self):
        categoría = None
        edadJugador= self.CalcularEdad()
        if 5 <= edadJugador <=7:
            categoría='PREBENJAMINES'
        elif 8 <= edadJugador <= 9:
            categoría='BENJAMINES'
        elif 10 <= edadJugador <= 11:
            categoría='ALEVINES'
        elif 12 <= edadJugador <= 13:
            categoría='INFANTIL'
        elif 14 <= edadJugador <= 15:
            categoría='CADETES'
        elif 16 <= edadJugador <= 18:
            categoría='JUVENIL'
        elif 19 <= edadJugador <= 40:
            categoría='MAYORES'
        elif 41 <= edadJugador <= 70:
            categoría='MASTER'
        else:
            categoría='NINGUNA'
        return categoría


# Métodos relacionados con la prueba de Pinolas
    def RegistrarPinolas(self, intentos, pinolas):
        self.intentosPinolas[intentos] = pinolas
    
    def CalcularTotalPinolas(self):
        totalPinolas = 0
        cantidadIntentos = len(self.intentosPinolas)
        for intentos in range(0, cantidadIntentos):
            totalPinolas = totalPinolas + self.intentosPinolas[intentos]
        return totalPinolas


    def IdentificarPeorIntento(self):
        índiceDeMejorIntento = 0
        pinolasEnMejorIntento = self.intentosPinolas[0]
        cantidadIntentos = len(self.intentosPinolas)
        for Intento in range(0,cantidadIntentos):
            if pinolasEnMejorIntento > self.intentosPinolas[Intento]:
                pinolasEnMejorIntento = self.intentosPinolas[Intento]
                índiceDeMejorIntento = Intento
        return índiceDeMejorIntento + 1, pinolasEnMejorIntento

    
    def IdentificarMejorIntento(self):
        índiceDePeorIntento = 0
        pinolasEnPeorIntento = self.intentosPinolas[0]
        cantidadIntentos = len(self.intentosPinolas)
        for intento in range(0,cantidadIntentos):
            if pinolasEnPeorIntento < self.intentosPinolas[intento]:
                pinolasEnPeorIntento = self.intentosPinolas[intento]
                índiceDePeorIntento = intento
        return índiceDePeorIntento + 1, pinolasEnPeorIntento

    def CalcucarPromedioPinolas(self):
        cantidadIntentos = len(self.intentosPinolas)
        return round(self.CalcularTotalPinolas() / cantidadIntentos)

    def DeterminarResultado(self):
        promedioEnPinolas = self.CalcucarPromedioPinolas()
        mejorIntento = self.IdentificarMejorIntento()[1]
        peorIntento = self.IdentificarPeorIntento()[1]
        diferenciaEntreIntentos = mejorIntento - peorIntento
        margenAceptado = round(0.4 * mejorIntento)
        if promedioEnPinolas >= 50 and diferenciaEntreIntentos < margenAceptado:
            return True
        else:
            return False