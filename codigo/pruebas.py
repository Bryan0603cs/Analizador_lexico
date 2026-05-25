# pruebas.py
# Pruebas básicas de los AFD y del analizador léxico.

from patrones import (
    validar_placa,
    validar_telefono,
    validar_fecha,
    validar_codigo,
    validar_correo,
    validar_url,
)
from analizador_lexico import analizar_texto


def probar(nombre, funcion, entrada, esperado):
    obtenido = funcion(entrada)
    estado = "APROBADO" if obtenido == esperado else "FALLÓ"
    print(f"{estado} | {nombre:10} | {entrada:28} | esperado={esperado} obtenido={obtenido}")
    return obtenido == esperado


def main():
    pruebas = [
        ("PLACA", validar_placa, "ABC123", True),
        ("PLACA", validar_placa, "AB1234", False),
        ("TELEFONO", validar_telefono, "3104567890", True),
        ("TELEFONO", validar_telefono, "2104567890", False),
        ("FECHA", validar_fecha, "15/05/2026", True),
        ("FECHA", validar_fecha, "40/15/2026", False),
        ("CODIGO", validar_codigo, "UQ-2026-001", True),
        ("CODIGO", validar_codigo, "2026-UQ-001", False),
        ("CORREO", validar_correo, "ana23@uq.edu.co", True),
        ("CORREO", validar_correo, "ana@.com", False),
        ("URL", validar_url, "https://www.uq.edu.co", True),
        ("URL", validar_url, "ftp://uq.edu", False),
    ]

    aprobadas = 0
    for nombre, funcion, entrada, esperado in pruebas:
        if probar(nombre, funcion, entrada, esperado):
            aprobadas += 1

    print("\nResultado:", aprobadas, "de", len(pruebas), "pruebas aprobadas")

    texto = "La estudiante Ana tiene correo ana23@uq.edu.co, teléfono 3104567890, placa ABC123, código UQ-2026-001 y sitio https://www.uq.edu.co."
    tokens = analizar_texto(texto)
    print("\nTokens encontrados:")
    for token in tokens:
        print(token)


if __name__ == "__main__":
    main()
