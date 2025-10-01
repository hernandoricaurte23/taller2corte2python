import tkinter as tk
from tkinter import ttk, messagebox

class FrmEstudiantes(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Formulario Estudiantes")
        self.geometry("500x400")
        
        
        self.estudiantes = {}

        
        tk.Label(self, text="Nombre:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.txtNombre = tk.Entry(self)
        self.txtNombre.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(self, text="Apellido:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.txtApellido = tk.Entry(self)
        self.txtApellido.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(self, text="Edad:").grid(row=2, column=0, padx=5, pady=5, sticky="w")
        self.txtEdad = tk.Entry(self)
        self.txtEdad.grid(row=2, column=1, padx=5, pady=5)

        tk.Label(self, text="Teléfono:").grid(row=3, column=0, padx=5, pady=5, sticky="w")
        self.txtTelefono = tk.Entry(self)
        self.txtTelefono.grid(row=3, column=1, padx=5, pady=5)

        tk.Label(self, text="Correo:").grid(row=4, column=0, padx=5, pady=5, sticky="w")
        self.txtCorreo = tk.Entry(self)
        self.txtCorreo.grid(row=4, column=1, padx=5, pady=5)

        tk.Label(self, text="Asignatura:").grid(row=5, column=0, padx=5, pady=5, sticky="w")
        self.cmbAsignaturas = ttk.Combobox(self, values=["Matemáticas", "Lengua", "Inglés", "Programación"])
        self.cmbAsignaturas.current(0)
        self.cmbAsignaturas.grid(row=5, column=1, padx=5, pady=5)

       
        self.btnGuardar = tk.Button(self, text="Guardar", command=self.guardar)
        self.btnGuardar.grid(row=6, column=0, padx=5, pady=10)

        self.btnListar = tk.Button(self, text="Listar", command=self.listar)
        self.btnListar.grid(row=6, column=1, padx=5, pady=10)

        
        self.txtAreaDatos = tk.Text(self, width=60, height=10)
        self.txtAreaDatos.grid(row=7, column=0, columnspan=2, padx=5, pady=10)

    def limpiarCampos(self):
        self.txtNombre.delete(0, tk.END)
        self.txtApellido.delete(0, tk.END)
        self.txtEdad.delete(0, tk.END)
        self.txtTelefono.delete(0, tk.END)
        self.txtCorreo.delete(0, tk.END)
        self.cmbAsignaturas.current(0)

    def guardar(self):
        nombre = self.txtNombre.get()
        apellido = self.txtApellido.get()
        edad = self.txtEdad.get()
        telefono = self.txtTelefono.get()
        correo = self.txtCorreo.get()
        asignatura = self.cmbAsignaturas.get()

        if not nombre or not apellido:
            messagebox.showwarning("Debe llenar al menos Nombre y Apellido")
            return

        clave = f"{nombre} {apellido}"
        valor = f"Edad: {edad}, Tel: {telefono}, Correo: {correo}, Asignatura: {asignatura}"
        self.estudiantes[clave] = valor

        messagebox.showinfo("Estudiante guardado correctamente")
        self.limpiarCampos()

    def listar(self):
        self.txtAreaDatos.delete("1.0", tk.END)
        for clave, valor in self.estudiantes.items():
            self.txtAreaDatos.insert(tk.END, f"{clave} -> {valor}\n")


if __name__ == "__main__":
    app = FrmEstudiantes()
    app.mainloop()
