import tkinter as tk
from tkinter import ttk


class CitaView:
    """Vista: dibuja la ventana con el formulario."""

    def __init__(self, master):
        self.master = master
        self.master.title("MINISO SAS - Citas médicas")
        self.master.geometry("800x780")
        self.crear_formulario()
        self.crear_tabla()

    def crear_formulario(self):
        # Marco que agrupa todo el formulario
        marco = tk.LabelFrame(self.master, text="Registro de cita médica", padx=10, pady=10)
        marco.pack(padx=10, pady=10, fill="x")
        marco.columnconfigure(1, weight=1)

        # --- Datos del paciente ---
        self.tipo_id = ttk.Combobox(marco, values=["RC", "TI", "CC"], state="readonly")
        self._poner_fila(marco, "Tipo de identificación *", self.tipo_id, 0)

        self.numero_id = tk.Entry(marco)
        self._poner_fila(marco, "Número de identificación *", self.numero_id, 1)

        self.primer_nombre = tk.Entry(marco)
        self._poner_fila(marco, "Primer nombre *", self.primer_nombre, 2)

        self.segundo_nombre = tk.Entry(marco)
        self._poner_fila(marco, "Segundo nombre", self.segundo_nombre, 3)

        self.primer_apellido = tk.Entry(marco)
        self._poner_fila(marco, "Primer apellido *", self.primer_apellido, 4)

        self.segundo_apellido = tk.Entry(marco)
        self._poner_fila(marco, "Segundo apellido", self.segundo_apellido, 5)

        self.fecha_nacimiento = tk.Entry(marco)
        self._poner_fila(marco, "Fecha de nacimiento (DD/MM/YYYY) *", self.fecha_nacimiento, 6)

        # La edad se calcula sola, por eso es de solo lectura
        self.edad_var = tk.StringVar()
        self.edad = tk.Entry(marco, textvariable=self.edad_var, state="readonly")
        self._poner_fila(marco, "Edad (años)", self.edad, 7)

        # --- Datos de la cita ---
        self.consultorio = tk.Entry(marco)
        self._poner_fila(marco, "Consultorio (Ej. I-201) *", self.consultorio, 8)

        self.fecha_cita = tk.Entry(marco)
        self._poner_fila(marco, "Fecha de la cita (DD/MM/YYYY) *", self.fecha_cita, 9)

        self.hora_cita = tk.Entry(marco)
        self._poner_fila(marco, "Hora de la cita (HH:MM) *", self.hora_cita, 10)

        # El valor lo asigna el sistema, también es de solo lectura
        self.valor_var = tk.StringVar()
        self.valor = tk.Entry(marco, textvariable=self.valor_var, state="readonly")
        self._poner_fila(marco, "Valor de la cita (COP)", self.valor, 11)

        # --- Botones ---
        marco_botones = tk.Frame(marco)
        marco_botones.grid(row=12, column=0, columnspan=2, pady=10)

        self.btn_registrar = tk.Button(marco_botones, text="Registrar")
        self.btn_registrar.pack(side=tk.LEFT, padx=5)

        self.btn_cancelar = tk.Button(marco_botones, text="Cancelar")
        self.btn_cancelar.pack(side=tk.LEFT, padx=5)

        self.btn_limpiar = tk.Button(marco_botones, text="Limpiar")
        self.btn_limpiar.pack(side=tk.LEFT, padx=5)

    def crear_tabla(self):
        # Marco de la tabla de citas
        marco_tabla = tk.LabelFrame(self.master, text="Citas registradas", padx=10, pady=10)
        marco_tabla.pack(padx=10, pady=(0, 10), fill="both", expand=True)

        # Botón refrescar
        self.btn_refrescar = tk.Button(marco_tabla, text="Refrescar")
        self.btn_refrescar.pack(anchor="e", pady=(0, 5))

        # Creación de la tabla
        self.tabla = ttk.Treeview(
            marco_tabla,
            columns=("identificacion", "fecha", "valor"),
            show="headings"
        )

        # Títulos de las columnas
        self.tabla.heading("identificacion", text="Identificación")
        self.tabla.heading("fecha", text="Fecha de la cita")
        self.tabla.heading("valor", text="Valor de la cita")

        # Tamaño de las columnas
        self.tabla.column("identificacion", width=200, anchor="center")
        self.tabla.column("fecha", width=150, anchor="center")
        self.tabla.column("valor", width=150, anchor="center")

        self.tabla.pack(fill="both", expand=True)

    def _poner_fila(self, marco, texto, campo, fila):
        """Pone una etiqueta a la izquierda y su campo a la derecha."""
        tk.Label(marco, text=texto).grid(row=fila, column=0, pady=3, sticky="w")
        campo.grid(row=fila, column=1, pady=3, padx=10, sticky="ew")