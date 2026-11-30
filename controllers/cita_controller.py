import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import webbrowser
from mysql.connector import Error
from models.cita_model import CitaModel
from controllers.valor_cita_controller import ValorCitaController


class CitaController:

    def __init__(self, view):
        self.view = view

        self.view.btn_registrar.config(command=self.registrar_cita)
        self.view.btn_cancelar.config(command=self.cancelar)
        self.view.btn_limpiar.config(command=self.limpiar_campos)
        self.view.btn_refrescar.config(command=self.refrescar_tabla)

        self.view.fecha_nacimiento.bind("<KeyRelease>", self.calcular_edad)

    def calcular_edad(self, event=None):
        self.view.valor_var.set("")

        try:
            nacimiento = datetime.strptime(
                self.view.fecha_nacimiento.get(), "%d/%m/%Y"
            ).date()

            hoy = datetime.today().date()

            if nacimiento > hoy:
                raise ValueError()

            edad = hoy.year - nacimiento.year

            if (hoy.month, hoy.day) < (nacimiento.month, nacimiento.day):
                edad -= 1

            self.view.edad_var.set(edad)

            self.calcular_valor(edad)

        except ValueError:
            self.view.edad_var.set("")
            self.view.valor_var.set("")

    def calcular_valor(self, edad):
        try:
            valor = ValorCitaController.obtener_valor(edad)

            if valor is not None:
                self.view.valor_var.set(str(valor))
            else:
                self.view.valor_var.set("")

        except Error as e:
            self.view.valor_var.set("")
            print("Error al consultar el valor de la cita:", e)

    def registrar_cita(self):
        self.calcular_edad()

        datos = {
            "tipo_identificacion": self.view.tipo_id.get(),
            "numero_identificacion": self.view.numero_id.get().strip(),
            "primer_nombre": self.view.primer_nombre.get().strip(),
            "segundo_nombre": self.view.segundo_nombre.get().strip(),
            "primer_apellido": self.view.primer_apellido.get().strip(),
            "segundo_apellido": self.view.segundo_apellido.get().strip(),
            "fecha_nacimiento": self.view.fecha_nacimiento.get().strip(),
            "edad": self.view.edad_var.get(),
            "consultorio": self.view.consultorio.get().strip(),
            "fecha_cita": self.view.fecha_cita.get().strip(),
            "hora_cita": self.view.hora_cita.get().strip(),
            "valor_cita": self.view.valor_var.get()
        }

        obligatorios = [
            "tipo_identificacion",
            "numero_identificacion",
            "primer_nombre",
            "primer_apellido",
            "fecha_nacimiento",
            "edad",
            "consultorio",
            "fecha_cita",
            "hora_cita"
        ]

        for campo in obligatorios:
            if not datos[campo]:
                messagebox.showwarning(
                    "Campos requeridos",
                    "Complete todos los campos obligatorios."
                )
                return

        try:
            datos["fecha_nacimiento"] = datetime.strptime(
                datos["fecha_nacimiento"], "%d/%m/%Y"
            ).date()

            datos["fecha_cita"] = datetime.strptime(
                datos["fecha_cita"], "%d/%m/%Y"
            ).date()

            datos["hora_cita"] = datetime.strptime(
                datos["hora_cita"], "%H:%M"
            ).time()

            datos["edad"] = int(datos["edad"])

        except ValueError:
            messagebox.showwarning(
                "Error",
                "Verifique el formato de la fecha y la hora."
            )
            return

        if not datos["valor_cita"]:
            messagebox.showwarning(
                "Valor de la cita",
                "No se pudo obtener el valor de la cita."
            )
            return

        try:
            cita = CitaModel(**datos)
            cita.guardar_cita()

            messagebox.showinfo(
                "Registro exitoso",
                "Cita registrada correctamente."
            )

            self.refrescar_tabla()
            self.limpiar_campos()

        except Error as e:
            messagebox.showerror(
                "Error de MySQL",
                str(e)
            )

    def obtener_citas(self):
        return CitaModel.obtener_citas()

    def refrescar_tabla(self):
        try:
            citas = self.obtener_citas()

            for fila in self.view.tabla.get_children():
                self.view.tabla.delete(fila)

            for cita in citas:

                identificacion = (
                    cita["tipo_identificacion"] + " " +
                    cita["numero_identificacion"]
                )

                fecha = cita["fecha_cita"]

                if hasattr(fecha, "strftime"):
                    fecha = fecha.strftime("%d/%m/%Y")

                self.view.tabla.insert(
                    "",
                    tk.END,
                    values=(
                        identificacion,
                        fecha,
                        cita["valor_cita"]
                    )
                )

        except Error as e:
            messagebox.showerror(
                "Error de MySQL",
                str(e)
            )

    def cancelar(self):
        webbrowser.open("https://www.google.com.co")

    def limpiar_campos(self):
        self.view.tipo_id.set("")
        self.view.numero_id.delete(0, tk.END)
        self.view.primer_nombre.delete(0, tk.END)
        self.view.segundo_nombre.delete(0, tk.END)
        self.view.primer_apellido.delete(0, tk.END)
        self.view.segundo_apellido.delete(0, tk.END)
        self.view.fecha_nacimiento.delete(0, tk.END)
        self.view.consultorio.delete(0, tk.END)
        self.view.fecha_cita.delete(0, tk.END)
        self.view.hora_cita.delete(0, tk.END)

        self.view.edad_var.set("")
        self.view.valor_var.set("")