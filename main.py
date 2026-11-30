import tkinter as tk
from views.cita_view import CitaView
from controllers.cita_controller import CitaController


if __name__ == "__main__":
    root = tk.Tk()

    view = CitaView(root)

    controller = CitaController(view)

    root.mainloop()