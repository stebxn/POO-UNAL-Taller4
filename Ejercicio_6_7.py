import tkinter as tk
from tkinter import messagebox

class ValidacionError(Exception):
    def __init__(self, mensaje):
        super().__init__(mensaje)

class Programador:
    def __init__(self, nombre, apellidos):
        self.nombre = nombre
        self.apellidos = apellidos
        self.validarDatos()

    def validarDatos(self):
        campos = [self.nombre, self.apellidos]
        nombres_campos = ["Nombre", "Apellidos"]

        for i, campo in enumerate(campos):
            nombre_campo = nombres_campos[i]
            
            if not campo:
                raise ValidacionError(f"El campo '{nombre_campo}' no puede estar vacío.")

            if len(campo) >= 20:
                raise ValidacionError(f"'{nombre_campo}' no debe tener 20 o más caracteres.")
            
            for char in campo:
                if char.isdigit():
                    raise ValidacionError(f"'{nombre_campo}' no puede contener dígitos.")

    def __str__(self):
        return f"{self.nombre} {self.apellidos}"

class EquipoMaratonProgramacion:
    def __init__(self, nombreEquipo, universidad, lenguaje):
        self.nombreEquipo = nombreEquipo
        self.universidad = universidad
        self.lenguajeProgramacion = lenguaje
        self.programadores = []
        self.MAX_INTEGRANTES = 3

    def estaLleno(self):
        return len(self.programadores) >= self.MAX_INTEGRANTES

    def anadirProgramador(self, programador):
        if self.estaLleno():
            raise ValidacionError("El equipo está completo (máx. 3 integrantes).")
        
        self.programadores.append(programador)

    def __str__(self):
        return f"Equipo: {self.nombreEquipo} ({self.universidad})"

class VentanaEquipo:
    def __init__(self, master):
        self.master = master
        master.title("Registro Maratón - Ejercicio 6.7")
        master.geometry("500x400")

        self.equipo = None

        # Frame Creación Equipo
        frame_creacion = tk.LabelFrame(master, text="Datos del Equipo", padx=10, pady=10)
        frame_creacion.pack(fill="x", padx=10, pady=10)
        
        tk.Label(frame_creacion, text="Nombre Equipo:").grid(row=0, column=0, sticky="w", pady=2)
        self.txt_nombre_equipo = tk.Entry(frame_creacion, width=40)
        self.txt_nombre_equipo.grid(row=0, column=1, pady=2)

        tk.Label(frame_creacion, text="Universidad:").grid(row=1, column=0, sticky="w", pady=2)
        self.txt_universidad = tk.Entry(frame_creacion, width=40)
        self.txt_universidad.grid(row=1, column=1, pady=2)

        tk.Label(frame_creacion, text="Lenguaje:").grid(row=2, column=0, sticky="w", pady=2)
        self.txt_lenguaje = tk.Entry(frame_creacion, width=40)
        self.txt_lenguaje.grid(row=2, column=1, pady=2)

        self.btn_crear_equipo = tk.Button(frame_creacion, text="Crear Equipo", command=self.crear_equipo)
        self.btn_crear_equipo.grid(row=3, column=0, columnspan=2, pady=10)

        # Frame Añadir Programador
        self.frame_programador = tk.LabelFrame(master, text="Añadir Programador", padx=10, pady=10)
        self.frame_programador.pack(fill="x", padx=10, pady=5)
        
        tk.Label(self.frame_programador, text="Nombre:").grid(row=0, column=0, sticky="w", pady=2)
        self.txt_nombre_prog = tk.Entry(self.frame_programador, width=30)
        self.txt_nombre_prog.grid(row=0, column=1, pady=2, padx=5)

        tk.Label(self.frame_programador, text="Apellidos:").grid(row=1, column=0, sticky="w", pady=2)
        self.txt_apellidos_prog = tk.Entry(self.frame_programador, width=30)
        self.txt_apellidos_prog.grid(row=1, column=1, pady=2, padx=5)

        self.btn_anadir_prog = tk.Button(self.frame_programador, text="Añadir Programador", command=self.anadir_programador_gui)
        self.btn_anadir_prog.grid(row=0, column=2, rowspan=2, padx=10)
        
        for child in self.frame_programador.winfo_children():
            child.config(state="disabled")

        # Frame Lista Equipo
        frame_lista = tk.LabelFrame(master, text="Integrantes", padx=10, pady=10)
        frame_lista.pack(fill="both", expand=True, padx=10, pady=5)
        
        self.lst_equipo = tk.Listbox(frame_lista)
        self.lst_equipo.pack(fill="both", expand=True)

    def crear_equipo(self):
        nombre = self.txt_nombre_equipo.get()
        uni = self.txt_universidad.get()
        lenguaje = self.txt_lenguaje.get()

        if not nombre or not uni or not lenguaje:
            messagebox.showwarning("Datos Incompletos", "Debe llenar todos los datos del equipo.")
            return

        self.equipo = EquipoMaratonProgramacion(nombre, uni, lenguaje)
        
        for child in self.frame_programador.winfo_children():
            child.config(state="normal")
        
        self.btn_crear_equipo.config(state="disabled")
        self.txt_nombre_equipo.config(state="disabled")
        self.txt_universidad.config(state="disabled")
        self.txt_lenguaje.config(state="disabled")
        self.actualizar_lista()

    def anadir_programador_gui(self):
        try:
            nombre = self.txt_nombre_prog.get()
            apellidos = self.txt_apellidos_prog.get()

            nuevo_programador = Programador(nombre, apellidos)
            
            self.equipo.anadirProgramador(nuevo_programador)
            
            self.actualizar_lista()
            self.txt_nombre_prog.delete(0, tk.END)
            self.txt_apellidos_prog.delete(0, tk.END)

            if self.equipo.estaLleno():
                for child in self.frame_programador.winfo_children():
                    child.config(state="disabled")
                messagebox.showinfo("Equipo Lleno", "El equipo ha alcanzado el máximo de 3 integrantes.")
                
        except ValidacionError as e:
            messagebox.showerror("Error de Validación", str(e))
        except Exception as e:
            messagebox.showerror("Error Inesperado", str(e))

    def actualizar_lista(self):
        self.lst_equipo.delete(0, tk.END)
        self.lst_equipo.insert(tk.END, f"{self.equipo.nombreEquipo} ({self.equipo.universidad})")
        self.lst_equipo.insert(tk.END, "--------------------")
        for prog in self.equipo.programadores:
            self.lst_equipo.insert(tk.END, f"  - {prog}")

if __name__ == "__main__":
    root = tk.Tk()
    app = VentanaEquipo(root)
    root.mainloop()