# Proyecto: Búsqueda y validación de patrones con AFD

Aplicación en Python para validar y buscar patrones usando Autómatas Finitos Deterministas.

## Características

- Validación individual de placa, teléfono, fecha, código institucional, correo y URL.
- Análisis de texto escrito por el usuario.
- Carga y análisis de archivos `.txt`, `.csv`, `.log`, `.py` o texto plano.
- Generación de tokens con lexema, categoría, fila y columna.
- Implementación manual sin `import re`.

## Ejecución

Desde la carpeta `codigo`:

```bash
python pruebas.py
python main.py
```

## Archivos principales

- `patrones.py`: contiene los AFD implementados estado por estado.
- `analizador_lexico.py`: recorre textos y genera tokens.
- `interfaz.py`: interfaz gráfica con tkinter.
- `main.py`: ejecuta la aplicación.
- `pruebas.py`: pruebas básicas del sistema.
