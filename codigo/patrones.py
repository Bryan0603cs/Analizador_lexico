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
# AFD 1: Placa vehicular colombiana simplificada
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
# AFD 2: Teléfono colombiano simplificado
# Patrón: 3 + 9 dígitos, ejemplo 3104567890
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
# Patrón: dd/mm/aaaa, ejemplo 15/05/2026
# ER: [0-9][0-9]/[0-9][0-9]/[0-9][0-9][0-9][0-9]
# Se agrega una verificación sencilla de rangos: día 1-31 y mes 1-12.
# -------------------------------------------------------------
def validar_fecha(w):
    estado = "q0"

    for c in w:
        if estado == "q0" and es_digito(c):
            estado = "q1"
        elif estado == "q1" and es_digito(c):
            estado = "q2"
        elif estado == "q2" and c == "/":
            estado = "q3"
        elif estado == "q3" and es_digito(c):
            estado = "q4"
        elif estado == "q4" and es_digito(c):
            estado = "q5"
        elif estado == "q5" and c == "/":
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

    if estado != "q10":
        return False

    dia = int(w[0:2])
    mes = int(w[3:5])
    anio = int(w[6:10])

    return 1 <= dia <= 31 and 1 <= mes <= 12 and anio >= 1900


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
# ER aproximada: [A-Za-z0-9._-]+@[A-Za-z][A-Za-z0-9-]*([.][A-Za-z][A-Za-z0-9-]*)+
# Estados:
# q0: inicio
# q1: parte local o usuario
# q2: se leyó @
# q3: segmento de dominio antes de un punto
# q4: se leyó punto, espera letra
# q5: segmento de dominio después de un punto (estado final)
# -------------------------------------------------------------
def validar_correo(w):
    estado = "q0"

    for c in w:
        if estado == "q0" and es_letra_o_digito(c):
            estado = "q1"

        elif estado == "q1" and (es_letra_o_digito(c) or c in "._-"):
            # Se permite punto, guion bajo o guion en la parte local.
            # También se mantiene simple para el alcance académico.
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
# Acepta: http://uq.edu, https://www.uq.edu.co
# ER aproximada: https?://[A-Za-z0-9][A-Za-z0-9-]*([.][A-Za-z][A-Za-z0-9-]*)+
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
        elif estado == "q4" and c == "s":
            estado = "q5"
        elif estado == "q4" and c == ":":
            estado = "q6"
        elif estado == "q5" and c == ":":
            estado = "q6"
        elif estado == "q6" and c == "/":
            estado = "q7"
        elif estado == "q7" and c == "/":
            estado = "q8"
        elif estado == "q8" and es_letra_o_digito(c):
            estado = "q9"
        elif estado == "q9" and (es_letra_o_digito(c) or c == "-"):
            estado = "q9"
        elif estado == "q9" and c == ".":
            estado = "q10"
        elif estado == "q10" and es_letra(c):
            estado = "q11"
        elif estado == "q11" and (es_letra_o_digito(c) or c == "-"):
            estado = "q11"
        elif estado == "q11" and c == ".":
            estado = "q10"
        else:
            return False

    return estado == "q11"


# -------------------------------------------------------------
# Función auxiliar para clasificar una cadena completa.
# Se usa en el analizador léxico y en la interfaz.
# -------------------------------------------------------------
def clasificar_lexema(w):
    if validar_url(w):
        return "URL"
    if validar_correo(w):
        return "CORREO"
    if validar_codigo(w):
        return "CODIGO_INSTITUCIONAL"
    if validar_fecha(w):
        return "FECHA"
    if validar_telefono(w):
        return "TELEFONO"
    if validar_placa(w):
        return "PLACA"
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
