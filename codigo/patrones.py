# patrones.py
# Implementación manual de patrones con Autómatas Finitos Deterministas (AFD).
# No se usa import re. Cada función recorre la cadena carácter por carácter.

LETRAS_MAYUSCULAS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
LETRAS_MINUSCULAS = "abcdefghijklmnopqrstuvwxyz"
LETRAS = LETRAS_MAYUSCULAS + LETRAS_MINUSCULAS
DIGITOS = "0123456789"


def es_mayuscula(c):
    return c in LETRAS_MAYUSCULAS


def es_letra(c):
    return c in LETRAS


def es_digito(c):
    return c in DIGITOS


def es_letra_o_digito(c):
    return es_letra(c) or es_digito(c)


# -------------------------------------------------------------
# AFD 1: Placa vehicular
# Patrón: LLLDDD, ejemplo ABC123
# ER: [A-Z][A-Z][A-Z][0-9][0-9][0-9]
# -------------------------------------------------------------
def validar_placa(w):
    estado = "q0"

    for c in w:
        if estado == "q0" and es_mayuscula(c):
            estado = "q1"
        elif estado == "q1" and es_mayuscula(c):
            estado = "q2"
        elif estado == "q2" and es_mayuscula(c):
            estado = "q3"
        elif estado == "q3" and es_digito(c):
            estado = "q4"
        elif estado == "q4" and es_digito(c):
            estado = "q5"
        elif estado == "q5" and es_digito(c):
            estado = "q6"
        else:
            return False

    return estado == "q6"


# -------------------------------------------------------------
# AFD 2: Teléfono colombiano
# Patrón: inicia en 3 y tiene 10 dígitos
# ER: 3[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]
# -------------------------------------------------------------
def validar_telefono(w):
    estado = "q0"

    for c in w:
        if estado == "q0" and c == "3":
            estado = "q1"
        elif estado == "q1" and es_digito(c):
            estado = "q2"
        elif estado == "q2" and es_digito(c):
            estado = "q3"
        elif estado == "q3" and es_digito(c):
            estado = "q4"
        elif estado == "q4" and es_digito(c):
            estado = "q5"
        elif estado == "q5" and es_digito(c):
            estado = "q6"
        elif estado == "q6" and es_digito(c):
            estado = "q7"
        elif estado == "q7" and es_digito(c):
            estado = "q8"
        elif estado == "q8" and es_digito(c):
            estado = "q9"
        elif estado == "q9" and es_digito(c):
            estado = "q10"
        else:
            return False

    return estado == "q10"


# -------------------------------------------------------------
# AFD 3: Fecha
# Patrón: dd/mm/aaaa
#
# Reglas:
# - Días 01 a 28 aceptan meses 01 a 12.
# - Días 29 y 30 aceptan meses excepto 02.
# - Día 31 acepta solo meses 01, 03, 05, 07, 08, 10 y 12.
# - Año: cuatro dígitos.
#
# Este AFD corresponde al lenguaje regular definido en el documento.
# No se valida año bisiesto; por tanto, 29/02 se rechaza.
# -------------------------------------------------------------
def validar_fecha(w):
    estado = "q0"

    for c in w:
        # Clasificación del día
        if estado == "q0" and c == "0":
            estado = "qD0"
        elif estado == "qD0" and c in "123456789":
            estado = "q28"

        elif estado == "q0" and c == "1":
            estado = "qD1"
        elif estado == "qD1" and es_digito(c):
            estado = "q28"

        elif estado == "q0" and c == "2":
            estado = "qD2"
        elif estado == "qD2" and c in "012345678":
            estado = "q28"
        elif estado == "qD2" and c == "9":
            estado = "q29"

        elif estado == "q0" and c == "3":
            estado = "qD3"
        elif estado == "qD3" and c == "0":
            estado = "q30"
        elif estado == "qD3" and c == "1":
            estado = "q31"

        # Primera barra
        elif estado == "q28" and c == "/":
            estado = "qS28"
        elif estado == "q29" and c == "/":
            estado = "qSNoFeb"
        elif estado == "q30" and c == "/":
            estado = "qSNoFeb"
        elif estado == "q31" and c == "/":
            estado = "qS31"

        # Meses para días 01 a 28: acepta 01 a 12
        elif estado == "qS28" and c == "0":
            estado = "qM28_0"
        elif estado == "qM28_0" and c in "123456789":
            estado = "qMesOK"

        elif estado == "qS28" and c == "1":
            estado = "qM28_1"
        elif estado == "qM28_1" and c in "012":
            estado = "qMesOK"

        # Meses para días 29 y 30: acepta todos excepto 02
        elif estado == "qSNoFeb" and c == "0":
            estado = "qMNF_0"
        elif estado == "qMNF_0" and c in "13456789":
            estado = "qMesOK"

        elif estado == "qSNoFeb" and c == "1":
            estado = "qMNF_1"
        elif estado == "qMNF_1" and c in "012":
            estado = "qMesOK"

        # Meses para día 31: acepta 01, 03, 05, 07, 08, 10 y 12
        elif estado == "qS31" and c == "0":
            estado = "qM31_0"
        elif estado == "qM31_0" and c in "13578":
            estado = "qMesOK"

        elif estado == "qS31" and c == "1":
            estado = "qM31_1"
        elif estado == "qM31_1" and c in "02":
            estado = "qMesOK"

        # Segunda barra y lectura del año
        elif estado == "qMesOK" and c == "/":
            estado = "qY0"
        elif estado == "qY0" and es_digito(c):
            estado = "qY1"
        elif estado == "qY1" and es_digito(c):
            estado = "qY2"
        elif estado == "qY2" and es_digito(c):
            estado = "qY3"
        elif estado == "qY3" and es_digito(c):
            estado = "qY4"

        else:
            return False

    return estado == "qY4"


# -------------------------------------------------------------
# AFD 4: Código institucional
# Patrón: UQ-AAAA-NNN, ejemplo UQ-2026-001
# ER: UQ-[0-9][0-9][0-9][0-9]-[0-9][0-9][0-9]
# -------------------------------------------------------------
def validar_codigo(w):
    estado = "q0"

    for c in w:
        if estado == "q0" and c == "U":
            estado = "q1"
        elif estado == "q1" and c == "Q":
            estado = "q2"
        elif estado == "q2" and c == "-":
            estado = "q3"
        elif estado == "q3" and es_digito(c):
            estado = "q4"
        elif estado == "q4" and es_digito(c):
            estado = "q5"
        elif estado == "q5" and es_digito(c):
            estado = "q6"
        elif estado == "q6" and es_digito(c):
            estado = "q7"
        elif estado == "q7" and c == "-":
            estado = "q8"
        elif estado == "q8" and es_digito(c):
            estado = "q9"
        elif estado == "q9" and es_digito(c):
            estado = "q10"
        elif estado == "q10" and es_digito(c):
            estado = "q11"
        else:
            return False

    return estado == "q11"


# -------------------------------------------------------------
# AFD 5: Correo electrónico simplificado con dominio compuesto
# Acepta: ana23@uq.edu y ana23@uq.edu.co
# ER: [A-Z,a-z,0-9,.,_,-]+@[A-Z,a-z][A-Z,a-z,0-9,-]*(.[A-Z,a-z][A-Z,a-z,0-9,-]*)+
# -------------------------------------------------------------
def validar_correo(w):
    estado = "q0"

    for c in w:
        if estado == "q0" and es_letra_o_digito(c):
            estado = "q1"

        elif estado == "q1" and (es_letra_o_digito(c) or c in "._-"):
            estado = "q1"

        elif estado == "q1" and c == "@":
            estado = "q2"

        elif estado == "q2" and es_letra(c):
            estado = "q3"

        elif estado == "q3" and (es_letra_o_digito(c) or c == "-"):
            estado = "q3"

        elif estado == "q3" and c == ".":
            estado = "q4"

        elif estado == "q4" and es_letra(c):
            estado = "q5"

        elif estado == "q5" and (es_letra_o_digito(c) or c == "-"):
            estado = "q5"

        elif estado == "q5" and c == ".":
            estado = "q4"

        else:
            return False

    return estado == "q5"


# -------------------------------------------------------------
# AFD 6: URL simplificada con dominio compuesto
# Acepta: http://uq.edu, https://uq.edu, https://www.uq.edu.co
# ER: http(s,ε)://[A-Z,a-z,0-9][A-Z,a-z,0-9,-]*(.[A-Z,a-z][A-Z,a-z,0-9,-]*)+
# También: https?://[A-Z,a-z,0-9][A-Z,a-z,0-9,-]*(.[A-Z,a-z][A-Z,a-z,0-9,-]*)+
# -------------------------------------------------------------
def validar_url(w):
    estado = "q0"

    for c in w:
        if estado == "q0" and c == "h":
            estado = "q1"
        elif estado == "q1" and c == "t":
            estado = "q2"
        elif estado == "q2" and c == "t":
            estado = "q3"
        elif estado == "q3" and c == "p":
            estado = "q4"

        # La s es opcional: http o https
        elif estado == "q4" and c == "s":
            estado = "q5"
        elif estado == "q4" and c == ":":
            estado = "q6"
        elif estado == "q5" and c == ":":
            estado = "q6"

        # Doble slash
        elif estado == "q6" and c == "/":
            estado = "q7"
        elif estado == "q7" and c == "/":
            estado = "q8"

        # Inicio del dominio
        elif estado == "q8" and es_letra_o_digito(c):
            estado = "q9"

        # Segmento del dominio antes del punto
        elif estado == "q9" and (es_letra_o_digito(c) or c == "-"):
            estado = "q9"
        elif estado == "q9" and c == ".":
            estado = "q10"

        # Después del punto debe venir una letra
        elif estado == "q10" and es_letra(c):
            estado = "q11"

        # Segmento después del punto
        elif estado == "q11" and (es_letra_o_digito(c) or c == "-"):
            estado = "q11"

        # Permite dominios compuestos como uq.edu.co
        elif estado == "q11" and c == ".":
            estado = "q10"

        else:
            return False

    return estado == "q11"


# -------------------------------------------------------------
# Clasificación de lexemas.
# Se usa en el analizador léxico y en la interfaz.
# El orden evita clasificaciones incorrectas.
# -------------------------------------------------------------
def clasificar_lexema(w):
    if validar_url(w):
        return "URL"
    if validar_correo(w):
        return "CORREO"
    if validar_codigo(w):
        return "CODIGO_INSTITUCIONAL"
    if validar_telefono(w):
        return "TELEFONO"
    if validar_placa(w):
        return "PLACA"
    if validar_fecha(w):
        return "FECHA"
    return "DESCONOCIDO"


def validar_por_categoria(categoria, valor):
    if categoria == "PLACA":
        return validar_placa(valor)
    if categoria == "TELEFONO":
        return validar_telefono(valor)
    if categoria == "FECHA":
        return validar_fecha(valor)
    if categoria == "CODIGO_INSTITUCIONAL":
        return validar_codigo(valor)
    if categoria == "CORREO":
        return validar_correo(valor)
    if categoria == "URL":
        return validar_url(valor)

    return False