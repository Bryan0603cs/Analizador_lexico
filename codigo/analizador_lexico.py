# analizador_lexico.py
# Analizador léxico sencillo basado en los AFD de patrones.py.
# Recorre el texto, forma lexemas candidatos y los clasifica como tokens.

from patrones import clasificar_lexema

CARACTERES_TOKEN = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789@._-/:"
CARACTERES_BORDE = ".,;:!?()[]{}\"'\n\t "


def es_caracter_de_token(c):
    return c in CARACTERES_TOKEN


def limpiar_bordes(lexema, columna_inicial):
    """Quita signos de puntuación al inicio y final sin afectar puntos internos."""
    inicio_recortado = 0

    while lexema and lexema[0] in CARACTERES_BORDE:
        lexema = lexema[1:]
        inicio_recortado += 1

    while lexema and lexema[-1] in CARACTERES_BORDE:
        lexema = lexema[:-1]

    return lexema, columna_inicial + inicio_recortado


def analizar_texto(texto):
    """
    Devuelve una lista de tokens reconocidos.
    Cada token contiene lexema, categoria, fila y columna.
    """
    tokens = []
    fila = 1
    columna = 1
    i = 0

    while i < len(texto):
        c = texto[i]

        if c == "\n":
            fila += 1
            columna = 1
            i += 1
            continue

        if not es_caracter_de_token(c):
            columna += 1
            i += 1
            continue

        fila_inicio = fila
        columna_inicio = columna
        lexema = ""

        while i < len(texto) and es_caracter_de_token(texto[i]):
            lexema += texto[i]
            i += 1
            columna += 1

        lexema_limpio, columna_limpia = limpiar_bordes(lexema, columna_inicio)

        if lexema_limpio:
            categoria = clasificar_lexema(lexema_limpio)
            if categoria != "DESCONOCIDO":
                tokens.append({
                    "lexema": lexema_limpio,
                    "categoria": categoria,
                    "fila": fila_inicio,
                    "columna": columna_limpia,
                })

    return tokens
