import tkinter as tk
from tkinter import scrolledtext

class VentanaExcepciones:

    def __init__(self, master):
        self.master = master
        master.title("Prueba Excepciones - Ejercicio 6.4")
        master.geometry("400x300")
        master.resizable(False, False)

        self.lbl_titulo = tk.Label(master, text="Simulador de Excepciones", font=("Arial", 14))
        self.lbl_titulo.pack(pady=10)

        self.frame_botones = tk.Frame(master)
        self.frame_botones.pack(pady=5)

        self.btn_caso1 = tk.Button(self.frame_botones, text="Simular Caso 1 (División por Cero)", command=self.simular_caso_1)
        self.btn_caso1.pack(side=tk.LEFT, padx=5)

        self.btn_caso2 = tk.Button(self.frame_botones, text="Simular Caso 2 (Objeto Nulo)", command=self.simular_caso_2)
        self.btn_caso2.pack(side=tk.LEFT, padx=5)

        self.txt_output = scrolledtext.ScrolledText(master, width=45, height=10, wrap=tk.WORD)
        self.txt_output.pack(pady=10, padx=10)
        self.txt_output.config(state=tk.DISABLED)

    def mostrar_mensaje(self, mensaje):
        self.txt_output.config(state=tk.NORMAL)
        self.txt_output.insert(tk.END, mensaje + "\n")
        self.txt_output.see(tk.END)
        self.txt_output.config(state=tk.DISABLED)

    def simular_caso_1(self):
        self.txt_output.config(state=tk.NORMAL)
        self.txt_output.delete('1.0', tk.END)
        self.txt_output.config(state=tk.DISABLED)
        self.mostrar_mensaje("--- Iniciando Caso 1 ---")
        try:
            self.mostrar_mensaje("Ingresando al primer try")
            cociente = 10000 / 0
            self.mostrar_mensaje("Después de la división")
        except ZeroDivisionError:
            self.mostrar_mensaje("División por cero")
        finally:
            self.mostrar_mensaje("Ingresando al primer finally")
        self.mostrar_mensaje("--- Finalizando Caso 1 ---")

    def simular_caso_2(self):
        self.txt_output.config(state=tk.NORMAL)
        self.txt_output.delete('1.0', tk.END)
        self.txt_output.config(state=tk.DISABLED)
        self.mostrar_mensaje("--- Iniciando Caso 2 ---")
        try:
            self.mostrar_mensaje("Ingresando al segundo try")
            objeto = None
            objeto.metodo_inexistente()
            self.mostrar_mensaje("Imprimiendo objeto")
        except ZeroDivisionError:
             self.mostrar_mensaje("División por cero")
        except AttributeError:
             self.mostrar_mensaje("Ocurrió una excepción de atributo (objeto nulo)")
        except Exception as e:
             self.mostrar_mensaje(f"Ocurrió una excepción general: {e}")
        finally:
             self.mostrar_mensaje("Ingresando al segundo finally")
        self.mostrar_mensaje("--- Finalizando Caso 2 ---")

if __name__ == "__main__":
    root = tk.Tk()
    app = VentanaExcepciones(root)
    root.mainloop()