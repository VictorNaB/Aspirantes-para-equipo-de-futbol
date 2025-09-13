def verificarSiEsEntero(númeroDigitado:str):
    # Retorna True o False si es posible la conversión
    try:
        númeroEntero = int(númeroDigitado)
        elNúmeroEsEntero = True
    except:
        elNúmeroEsEntero = False
    return elNúmeroEsEntero