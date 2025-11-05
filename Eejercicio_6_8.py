import tkinter as tk
from tkinter import filedialog, scrolledtext, messagebox

class VentanaLectorArchivos:
    def __init__(self, master):
        self.master = master
        master.title("Lector de Archivos - Ejercicio 6.8")
        master.geometry("500x400")

        self.frame_selector = tk.Frame(master, padx=10, pady=10)
        self.frame_selector.pack(fill="x")

        self.lbl_path = tk.Label(self.frame_selector, text="Archivo:")
        self.lbl_path.pack(side=tk.LEFT, padx=5)

        self.txt_path = tk.Entry(self.frame_selector, width=40)
        self.txt_path.pack(side=tk.LEFT, fill="x", expand=True, padx=5)

        self.btn_browse = tk.Button(self.frame_selector, text="Examinar...", command=self.browse_file)
        self.btn_browse.pack(side=tk.LEFT, padx=5)

        self.btn_read = tk.Button(master, text="Leer Archivo", command=self.read_file)
        self.btn_read.pack(pady=5)

        self.frame_contenido = tk.LabelFrame(master, text="Contenido del Archivo", padx=10, pady=10)
        self.frame_contenido.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.txt_content = scrolledtext.ScrolledText(self.frame_contenido, wrap=tk.WORD)
        self.txt_content.pack(fill="both", expand=True)
        self.txt_content.config(state=tk.DISABLED)

    def browse_file(self):
        filepath = filedialog.askopenfilename(
            title="Seleccionar archivo de texto",
            filetypes=(("Archivos de Texto", "*.txt"), ("Todos los archivos", "*.*"))
        )
        if filepath:
            self.txt_path.delete(0, tk.END)
            self.txt_path.insert(0, filepath)

    def read_file(self):
        filepath = self.txt_path.get()
        
        self.txt_content.config(state=tk.NORMAL)
        self.txt_content.delete('1.0', tk.END)
        
        try:
            if not filepath:
                raise FileNotFoundError("No se ha seleccionado ningún archivo.")
            
            with open(filepath, "r", encoding="utf-8") as f:
                contenido = f.read().upper()
                self.txt_content.insert(tk.END, contenido)
        except FileNotFoundError:
            messagebox.showerror("Error", f"Archivo no encontrado:\n{filepath}")
            self.txt_content.insert(tk.END, "--- ARCHIVO NO ENCONTRADO ---")
        except Exception as e:
            messagebox.showerror("Error de Lectura", f"No se pudo leer el archivo.\nError: {e}")
            self.txt_content.insert(tk.END, f"--- ERROR DE LECTURA: {e} ---")
        finally:
            self.txt_content.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = VentanaLectorArchivos(root)
    root.mainloop()