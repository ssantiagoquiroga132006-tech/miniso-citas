import tkinter as tk
from views.cita_view import CitaView

if __name__ == "__main__":
    root = tk.Tk()          # crea la ventana principal
    view = CitaView(root)   # le pone el formulario
    root.mainloop()         # mantiene la ventana abierta