import tkinter as tk
from tkinter import messagebox
import math

class CalculadoraSegura:

    def __init__(self, master):
        self.master = master
        master.title("Cálculos Seguros - Ejercicio 6.6")
        master.geometry("350x200")
        master.resizable(False, False)

        self.frame = tk.Frame(master, padx=15, pady=15)
        self.frame.pack()

        self.lbl_instruccion = tk.Label(self.frame, text="Ingrese un número:")
        self.lbl_instruccion.grid(row=0, column=0, sticky="w", pady=5)

        self.txt_numero = tk.Entry(self.frame, width=20)
        self.txt_numero.grid(row=0, column=1, pady=5)

        self.btn_calcular = tk.Button(self.frame, text="Calcular", command=self.calcular)
        self.btn_calcular.grid(row=1, column=0, columnspan=2, pady=10)

        self.lbl_resultado_log = tk.Label(self.frame, text="Logaritmo Neperiano: ")
        self.lbl_resultado_log.grid(row=2, column=0, columnspan=2, sticky="w", pady=5)
        
        self.lbl_resultado_raiz = tk.Label(self.frame, text="Raíz Cuadrada: ")
        self.lbl_resultado_raiz.grid(row=3, column=0, columnspan=2, sticky="w", pady=5)

    def calcular(self):
        self.lbl_resultado_log.config(text="Logaritmo Neperiano: ", fg="black")
        self.lbl_resultado_raiz.config(text="Raíz Cuadrada: ", fg="black")

        try:
            valor_str = self.txt_numero.get()
            if valor_str == "":
                raise ValueError("El campo no puede estar vacío.")

            valor = float(valor_str)

            if valor < 0:
                raise ValueError("El valor debe ser un número positivo.")

            resultado_log = math.log(valor)
            resultado_raiz = math.sqrt(valor)

            self.lbl_resultado_log.config(text=f"Logaritmo Neperiano: {resultado_log:.4f}", fg="green")
            self.lbl_resultado_raiz.config(text=f"Raíz Cuadrada: {resultado_raiz:.4f}", fg="green")

        except ValueError as e:
            error_msg = f"Error: {e}"
            self.lbl_resultado_log.config(text="Logaritmo Neperiano: ERROR", fg="red")
            self.lbl_resultado_raiz.config(text="Raíz Cuadrada: ERROR", fg="red")
            messagebox.showerror("Error de Valor", error_msg)
            
        except Exception as e:
            error_msg = f"Error inesperado: {e}"
            self.lbl_resultado_log.config(text="Logaritmo Neperiano: ERROR", fg="red")
            self.lbl_resultado_raiz.config(text="Raíz Cuadrada: ERROR", fg="red")
            messagebox.showerror("Error Inesperado", error_msg)

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculadoraSegura(root)
    root.mainloop()