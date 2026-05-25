# interfaz.py
# Interfaz gráfica mejorada para la búsqueda y validación de patrones con AFD.
# Usa tkinter, que forma parte de Python. No usa librerías de expresiones regulares.

import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from patrones import validar_por_categoria
from analizador_lexico import analizar_texto


class AplicacionAFD:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Búsqueda y validación de patrones con AFD")
        self.ventana.geometry("1080x720")
        self.ventana.minsize(980, 650)
        self.ruta_archivo = None

        self.configurar_estilos()
        self.crear_encabezado()
        self.crear_pestanas()

    def configurar_estilos(self):
        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure("Titulo.TLabel", font=("Segoe UI", 18, "bold"))
        estilo.configure("Subtitulo.TLabel", font=("Segoe UI", 10))
        estilo.configure("TLabelframe.Label", font=("Segoe UI", 10, "bold"))
        estilo.configure("TButton", font=("Segoe UI", 9), padding=6)
        estilo.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"))
        estilo.configure("Treeview", rowheight=24)

    def crear_encabezado(self):
        marco = ttk.Frame(self.ventana, padding=(18, 12))
        marco.pack(fill="x")

        titulo = ttk.Label(
            marco,
            text="Proyecto: Búsqueda y validación de patrones con AFD",
            style="Titulo.TLabel",
        )
        titulo.pack(anchor="center")

        subtitulo = ttk.Label(
            marco,
            text="Validación de entradas, análisis de texto y análisis de archivos sin usar librería re",
            style="Subtitulo.TLabel",
        )
        subtitulo.pack(anchor="center", pady=(4, 0))

    def crear_pestanas(self):
        self.pestanas = ttk.Notebook(self.ventana)
        self.pestanas.pack(fill="both", expand=True, padx=18, pady=(0, 18))

        self.tab_validacion = ttk.Frame(self.pestanas, padding=12)
        self.tab_analisis = ttk.Frame(self.pestanas, padding=12)
        self.tab_ayuda = ttk.Frame(self.pestanas, padding=12)

        self.pestanas.add(self.tab_validacion, text="Validación individual")
        self.pestanas.add(self.tab_analisis, text="Análisis de texto o archivo")
        self.pestanas.add(self.tab_ayuda, text="Cómo funciona")

        self.crear_tab_validacion()
        self.crear_tab_analisis()
        self.crear_tab_ayuda()

    # ---------------------------------------------------------
    # Pestaña 1: validación individual
    # ---------------------------------------------------------
    def crear_tab_validacion(self):
        contenedor = ttk.Frame(self.tab_validacion)
        contenedor.pack(fill="both", expand=True)
        contenedor.columnconfigure(0, weight=1)
        contenedor.columnconfigure(1, weight=2)
        contenedor.rowconfigure(0, weight=1)

        marco_formulario = ttk.Labelframe(contenedor, text="Datos a validar", padding=14)
        marco_formulario.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        self.campos = {}
        datos = [
            ("PLACA", "Placa vehicular", "ABC123"),
            ("TELEFONO", "Teléfono colombiano", "3104567890"),
            ("FECHA", "Fecha", "15/05/2026"),
            ("CODIGO_INSTITUCIONAL", "Código institucional", "UQ-2026-001"),
            ("CORREO", "Correo electrónico", "ana23@uq.edu.co"),
            ("URL", "URL", "https://www.uq.edu.co"),
        ]

        for fila, (categoria, etiqueta, ejemplo) in enumerate(datos):
            ttk.Label(marco_formulario, text=etiqueta).grid(row=fila, column=0, sticky="w", pady=5)
            entrada = ttk.Entry(marco_formulario, width=36)
            entrada.grid(row=fila, column=1, sticky="ew", pady=5, padx=(8, 0))
            entrada.insert(0, ejemplo)
            self.campos[categoria] = entrada

        marco_formulario.columnconfigure(1, weight=1)

        botones = ttk.Frame(marco_formulario)
        botones.grid(row=len(datos), column=0, columnspan=2, pady=(14, 0))
        ttk.Button(botones, text="Validar formulario", command=self.validar_formulario).pack(side="left", padx=4)
        ttk.Button(botones, text="Limpiar", command=self.limpiar_formulario).pack(side="left", padx=4)
        ttk.Button(botones, text="Cargar ejemplos", command=self.cargar_ejemplos).pack(side="left", padx=4)

        marco_resultados = ttk.Labelframe(contenedor, text="Resultado de validación", padding=14)
        marco_resultados.grid(row=0, column=1, sticky="nsew")
        marco_resultados.rowconfigure(0, weight=1)
        marco_resultados.columnconfigure(0, weight=1)

        columnas = ("patron", "valor", "estado", "explicacion")
        self.tabla_validacion = ttk.Treeview(marco_resultados, columns=columnas, show="headings")
        self.tabla_validacion.heading("patron", text="Patrón")
        self.tabla_validacion.heading("valor", text="Valor ingresado")
        self.tabla_validacion.heading("estado", text="Estado")
        self.tabla_validacion.heading("explicacion", text="Explicación")
        self.tabla_validacion.column("patron", width=140, anchor="w")
        self.tabla_validacion.column("valor", width=230, anchor="w")
        self.tabla_validacion.column("estado", width=90, anchor="center")
        self.tabla_validacion.column("explicacion", width=360, anchor="w")
        self.tabla_validacion.grid(row=0, column=0, sticky="nsew")

        barra = ttk.Scrollbar(marco_resultados, orient="vertical", command=self.tabla_validacion.yview)
        self.tabla_validacion.configure(yscrollcommand=barra.set)
        barra.grid(row=0, column=1, sticky="ns")

    def limpiar_tabla(self, tabla):
        for item in tabla.get_children():
            tabla.delete(item)

    def validar_formulario(self):
        self.limpiar_tabla(self.tabla_validacion)

        explicaciones = {
            "PLACA": "Debe tener 3 letras mayúsculas seguidas de 3 dígitos.",
            "TELEFONO": "Debe iniciar en 3 y tener exactamente 10 dígitos.",
            "FECHA": "Debe tener formato dd/mm/aaaa y rangos básicos válidos.",
            "CODIGO_INSTITUCIONAL": "Debe tener formato UQ-AAAA-NNN.",
            "CORREO": "Debe tener usuario, @ y dominio con segmentos separados por punto.",
            "URL": "Debe iniciar con http:// o https:// y tener dominio válido.",
        }

        nombres = {
            "PLACA": "Placa",
            "TELEFONO": "Teléfono",
            "FECHA": "Fecha",
            "CODIGO_INSTITUCIONAL": "Código",
            "CORREO": "Correo",
            "URL": "URL",
        }

        for categoria, entrada in self.campos.items():
            valor = entrada.get().strip()
            valido = validar_por_categoria(categoria, valor)
            estado = "Aceptado" if valido else "Rechazado"
            self.tabla_validacion.insert(
                "",
                "end",
                values=(nombres[categoria], valor, estado, explicaciones[categoria]),
            )

    def limpiar_formulario(self):
        for entrada in self.campos.values():
            entrada.delete(0, "end")
        self.limpiar_tabla(self.tabla_validacion)

    def cargar_ejemplos(self):
        ejemplos = {
            "PLACA": "ABC123",
            "TELEFONO": "3104567890",
            "FECHA": "15/05/2026",
            "CODIGO_INSTITUCIONAL": "UQ-2026-001",
            "CORREO": "ana23@uq.edu.co",
            "URL": "https://www.uq.edu.co",
        }
        for categoria, valor in ejemplos.items():
            self.campos[categoria].delete(0, "end")
            self.campos[categoria].insert(0, valor)

    # ---------------------------------------------------------
    # Pestaña 2: análisis de texto o archivo
    # ---------------------------------------------------------
    def crear_tab_analisis(self):
        self.tab_analisis.rowconfigure(1, weight=2)
        self.tab_analisis.rowconfigure(3, weight=2)
        self.tab_analisis.columnconfigure(0, weight=1)

        marco_botones = ttk.Frame(self.tab_analisis)
        marco_botones.grid(row=0, column=0, sticky="ew", pady=(0, 8))

        ttk.Button(marco_botones, text="Cargar archivo", command=self.cargar_archivo).pack(side="left", padx=(0, 6))
        ttk.Button(marco_botones, text="Analizar texto", command=self.analizar_texto_interfaz).pack(side="left", padx=6)
        ttk.Button(marco_botones, text="Limpiar", command=self.limpiar_analisis).pack(side="left", padx=6)

        self.etiqueta_archivo = ttk.Label(marco_botones, text="Archivo: no seleccionado")
        self.etiqueta_archivo.pack(side="left", padx=14)

        marco_texto = ttk.Labelframe(self.tab_analisis, text="Texto ingresado o cargado desde archivo", padding=8)
        marco_texto.grid(row=1, column=0, sticky="nsew")
        marco_texto.rowconfigure(0, weight=1)
        marco_texto.columnconfigure(0, weight=1)

        self.texto_entrada = tk.Text(marco_texto, height=9, wrap="word", font=("Consolas", 10))
        self.texto_entrada.grid(row=0, column=0, sticky="nsew")
        scroll_texto = ttk.Scrollbar(marco_texto, orient="vertical", command=self.texto_entrada.yview)
        self.texto_entrada.configure(yscrollcommand=scroll_texto.set)
        scroll_texto.grid(row=0, column=1, sticky="ns")

        texto_demo = (
            "La estudiante Ana tiene correo ana23@uq.edu.co, teléfono 3104567890, "
            "placa ABC123, código UQ-2026-001 y sitio https://www.uq.edu.co."
        )
        self.texto_entrada.insert("1.0", texto_demo)

        ttk.Label(self.tab_analisis, text="Tokens reconocidos").grid(row=2, column=0, sticky="w", pady=(10, 4))

        marco_tokens = ttk.Frame(self.tab_analisis)
        marco_tokens.grid(row=3, column=0, sticky="nsew")
        marco_tokens.rowconfigure(0, weight=1)
        marco_tokens.columnconfigure(0, weight=1)

        columnas = ("lexema", "categoria", "fila", "columna")
        self.tabla_tokens = ttk.Treeview(marco_tokens, columns=columnas, show="headings")
        self.tabla_tokens.heading("lexema", text="Lexema")
        self.tabla_tokens.heading("categoria", text="Categoría")
        self.tabla_tokens.heading("fila", text="Fila")
        self.tabla_tokens.heading("columna", text="Columna")
        self.tabla_tokens.column("lexema", width=360, anchor="w")
        self.tabla_tokens.column("categoria", width=180, anchor="center")
        self.tabla_tokens.column("fila", width=80, anchor="center")
        self.tabla_tokens.column("columna", width=90, anchor="center")
        self.tabla_tokens.grid(row=0, column=0, sticky="nsew")

        scroll_tokens = ttk.Scrollbar(marco_tokens, orient="vertical", command=self.tabla_tokens.yview)
        self.tabla_tokens.configure(yscrollcommand=scroll_tokens.set)
        scroll_tokens.grid(row=0, column=1, sticky="ns")

    def cargar_archivo(self):
        ruta = filedialog.askopenfilename(
            title="Seleccionar archivo de texto",
            filetypes=[
                ("Archivos de texto", "*.txt"),
                ("Archivos CSV", "*.csv"),
                ("Archivos LOG", "*.log"),
                ("Archivos Python", "*.py"),
                ("Todos los archivos", "*.*"),
            ],
        )

        if not ruta:
            return

        try:
            try:
                with open(ruta, "r", encoding="utf-8") as archivo:
                    contenido = archivo.read()
            except UnicodeDecodeError:
                with open(ruta, "r", encoding="latin-1") as archivo:
                    contenido = archivo.read()

            self.ruta_archivo = ruta
            self.etiqueta_archivo.config(text="Archivo: " + ruta)
            self.texto_entrada.delete("1.0", "end")
            self.texto_entrada.insert("1.0", contenido)
            self.analizar_texto_interfaz()
        except Exception as error:
            messagebox.showerror("Error al cargar archivo", str(error))

    def analizar_texto_interfaz(self):
        self.limpiar_tabla(self.tabla_tokens)
        texto = self.texto_entrada.get("1.0", "end")
        tokens = analizar_texto(texto)

        for token in tokens:
            self.tabla_tokens.insert(
                "",
                "end",
                values=(token["lexema"], token["categoria"], token["fila"], token["columna"]),
            )

        if not tokens:
            messagebox.showinfo("Análisis terminado", "No se encontraron patrones válidos en el texto.")

    def limpiar_analisis(self):
        self.texto_entrada.delete("1.0", "end")
        self.limpiar_tabla(self.tabla_tokens)
        self.ruta_archivo = None
        self.etiqueta_archivo.config(text="Archivo: no seleccionado")

    # ---------------------------------------------------------
    # Pestaña 3: ayuda
    # ---------------------------------------------------------
    def crear_tab_ayuda(self):
        self.tab_ayuda.rowconfigure(0, weight=1)
        self.tab_ayuda.columnconfigure(0, weight=1)

        texto = tk.Text(self.tab_ayuda, wrap="word", font=("Segoe UI", 10), padx=12, pady=12)
        texto.grid(row=0, column=0, sticky="nsew")
        scroll = ttk.Scrollbar(self.tab_ayuda, orient="vertical", command=texto.yview)
        texto.configure(yscrollcommand=scroll.set)
        scroll.grid(row=0, column=1, sticky="ns")

        contenido = """
FUNCIONAMIENTO GENERAL DEL SISTEMA

El sistema valida cadenas mediante Autómatas Finitos Deterministas (AFD). Cada patrón se implementa con una función propia. Dentro de cada función existe una variable llamada estado, que inicia normalmente en q0.

Ejemplo de idea general:

estado = q0
leer símbolo por símbolo
si el símbolo cumple la regla del estado actual, avanzar a otro estado
si aparece un símbolo no permitido, rechazar
si al final la cadena termina en un estado final, aceptar

¿QUÉ SIGNIFICAN q0, q1, q2...?

q0 representa el estado inicial, es decir, el punto desde donde empieza a leer el autómata.
q1, q2, q3... representan avances parciales en el reconocimiento del patrón.
Un estado final, por ejemplo q6, significa que la cadena ya cumplió toda la estructura esperada.

EJEMPLO CON PLACA ABC123

Patrón: tres letras mayúsculas seguidas de tres dígitos.

q0 espera la primera letra.
q1 significa que ya se reconoció una letra.
q2 significa que ya se reconocieron dos letras.
q3 significa que ya se reconocieron tres letras.
q4 significa que ya se reconoció el primer dígito.
q5 significa que ya se reconocieron dos dígitos.
q6 significa que se reconocieron tres letras y tres dígitos. Por eso q6 es estado final.

Recorrido:
ABC123 => q0 -> q1 -> q2 -> q3 -> q4 -> q5 -> q6

ANÁLISIS LÉXICO

Además de validar campos individuales, el sistema puede analizar un texto completo o un archivo. Para eso recorre el contenido, forma posibles lexemas y los clasifica como tokens.

Cada token tiene:
- Lexema: cadena encontrada.
- Categoría: tipo de patrón reconocido.
- Fila: línea donde aparece.
- Columna: posición donde inicia.

Ejemplo:
Lexema: ana23@uq.edu.co
Categoría: CORREO
Fila: 1
Columna: 32

ARCHIVOS

La opción Cargar archivo permite seleccionar archivos .txt, .csv, .log, .py o cualquier archivo de texto. El contenido se carga en la caja de texto y se analiza con los mismos AFD.
"""
        texto.insert("1.0", contenido.strip())
        texto.config(state="disabled")


def iniciar_interfaz():
    ventana = tk.Tk()
    AplicacionAFD(ventana)
    ventana.mainloop()
