# analizador_lexico.py
# Analizador léxico sencillo basado en los AFD de patrones.py.
# Recorre el texto, forma lexemas candidatos y los clasifica como tokens.
# No se usa import re.

from patrones import clasificar_lexema


# Caracteres que pueden formar parte de algún patrón del proyecto.
# Se incluyen:
# - letras y dígitos para placas, correos, URL y teléfonos
# - @ para correos
# - . _ - para correos, códigos y URL
# - / para fechas y URL
# - : para URL
CARACTERES_TOKEN = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789@._-/:"

# Signos que pueden aparecer alrededor de un lexema dentro de un texto.
# Se eliminan solo si aparecen al inicio o al final del lexema candidato.
CARACTERES_BORDE = ".,;:!?()[]{}\"'\n\t "


def es_caracter_de_token(c):
    return c in CARACTERES_TOKEN


def limpiar_bordes(lexema, columna_inicial):
    """
    Quita signos de puntuación al inicio y al final del lexema,
    sin eliminar símbolos internos como puntos, guiones, @, / o :.
    También ajusta la columna si se recortan caracteres al inicio.
    """
    inicio_recortado = 0

    while len(lexema) > 0 and lexema[0] in CARACTERES_BORDE:
        lexema = lexema[1:]
        inicio_recortado += 1

    while len(lexema) > 0 and lexema[-1] in CARACTERES_BORDE:
        lexema = lexema[:-1]

    return lexema, columna_inicial + inicio_recortado


def analizar_texto(texto):
    """
    Devuelve una lista de tokens reconocidos.

    Cada token contiene:
    - lexema
    - categoria
    - fila
    - columna
    """
    tokens = []
    fila = 1
    columna = 1
    i = 0

    while i < len(texto):
        c = texto[i]

        # Control de salto de línea
        if c == "\n":
            fila += 1
            columna = 1
            i += 1
            continue

        # Si el carácter no puede pertenecer a ningún patrón, se ignora.
        if not es_caracter_de_token(c):
            columna += 1
            i += 1
            continue

        fila_inicio = fila
        columna_inicio = columna
        lexema = ""

        # Se forma un posible lexema carácter por carácter.
        while i < len(texto) and es_caracter_de_token(texto[i]):
            lexema += texto[i]
            i += 1
            columna += 1

        # Se limpian signos externos como coma o punto final.
        lexema_limpio, columna_limpia = limpiar_bordes(lexema, columna_inicio)

        if lexema_limpio:
            categoria = clasificar_lexema(lexema_limpio)

            if categoria != "DESCONOCIDO":
                tokens.append({
                    "lexema": lexema_limpio,
                    "categoria": categoria,
                    "fila": fila_inicio,
                    "columna": columna_limpia
                })

    return tokens