import tkinter as tk
from tkinter import messagebox

class EdadInvalidaError(Exception):
    def __init__(self, mensaje):
        super().__init__(mensaje)

class Vendedor:
    def __init__(self, nombre, apellidos):
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = 0

    def verificarEdad(self, edad):
        if edad < 0 or edad > 120:
            raise EdadInvalidaError("La edad no puede ser negativa ni mayor a 120.")
        if edad < 18:
            raise EdadInvalidaError("El vendedor debe ser mayor de 18 años.")
        
        self.edad = edad

    def imprimir(self):
        return f"Vendedor: {self.nombre} {self.apellidos}, Edad: {self.edad}"

class VentanaVendedor:
    def __init__(self, master):
        self.master = master
        master.title("Registro Vendedor - Ejercicio 6.5")
        master.geometry("400x250")
        master.resizable(False, False)

        self.frame = tk.Frame(master, padx=10, pady=10)
        self.frame.pack()

        self.lbl_nombre = tk.Label(self.frame, text="Nombre:")
        self.lbl_nombre.grid(row=0, column=0, sticky="w", pady=5)
        self.txt_nombre = tk.Entry(self.frame, width=30)
        self.txt_nombre.grid(row=0, column=1, pady=5)

        self.lbl_apellidos = tk.Label(self.frame, text="Apellidos:")
        self.lbl_apellidos.grid(row=1, column=0, sticky="w", pady=5)
        self.txt_apellidos = tk.Entry(self.frame, width=30)
        self.txt_apellidos.grid(row=1, column=1, pady=5)

        self.lbl_edad = tk.Label(self.frame, text="Edad:")
        self.lbl_edad.grid(row=2, column=0, sticky="w", pady=5)
        self.txt_edad = tk.Entry(self.frame, width=10)
        self.txt_edad.grid(row=2, column=1, sticky="w", pady=5)

        self.btn_registrar = tk.Button(self.frame, text="Registrar", command=self.registrar)
        self.btn_registrar.grid(row=3, column=0, columnspan=2, pady=20)

        self.lbl_resultado = tk.Label(self.frame, text="", fg="blue")
        self.lbl_resultado.grid(row=4, column=0, columnspan=2, pady=10)

    def limpiar_resultado(self):
        self.lbl_resultado.config(text="")

    def registrar(self):
        self.limpiar_resultado()
        try:
            nombre = self.txt_nombre.get()
            apellidos = self.txt_apellidos.get()
            
            if not nombre or not apellidos:
                raise EdadInvalidaError("Nombre y Apellidos no pueden estar vacíos.")
            
            vendedor = Vendedor(nombre, apellidos)
            
            edad_str = self.txt_edad.get()
            if not edad_str.isdigit():
                raise EdadInvalidaError("La edad debe ser un número.")
                
            edad = int(edad_str)
            vendedor.verificarEdad(edad)
            
            self.lbl_resultado.config(text=vendedor.imprimir(), fg="green")
            
        except EdadInvalidaError as e:
            self.lbl_resultado.config(text=f"Error: {e}", fg="red")
        except Exception as e:
            self.lbl_resultado.config(text=f"Error inesperado: {e}", fg="red")

if __name__ == "__main__":
    root = tk.Tk()
    app = VentanaVendedor(root)
    root.mainloop()
    