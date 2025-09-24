import tkinter as tk
from tkinter import ttk, messagebox


class UserView:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestor de Usuarios - MVC")
        self.root.geometry("600x400")

        # Variables para los campos de entrada
        self.name_var = tk.StringVar()
        self.email_var = tk.StringVar()

        self.setup_ui()

    def setup_ui(self):
        """Configurar la interfaz de usuario"""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Campos de entrada
        ttk.Label(main_frame, text="Nombre:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.name_entry = ttk.Entry(main_frame, textvariable=self.name_var, width=30)
        self.name_entry.grid(row=0, column=1, pady=5, padx=(10, 0))

        ttk.Label(main_frame, text="Email:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.email_entry = ttk.Entry(main_frame, textvariable=self.email_var, width=30)
        self.email_entry.grid(row=1, column=1, pady=5, padx=(10, 0))

        # Botones
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=10)

        self.add_button = ttk.Button(button_frame, text="Agregar Usuario")
        self.add_button.pack(side=tk.LEFT, padx=5)

        self.delete_button = ttk.Button(button_frame, text="Eliminar Usuario")
        self.delete_button.pack(side=tk.LEFT, padx=5)

        self.clear_button = ttk.Button(button_frame, text="Limpiar", command=self.clear_fields)
        self.clear_button.pack(side=tk.LEFT, padx=5)

        # Lista de usuarios
        ttk.Label(main_frame, text="Lista de Usuarios:").grid(row=3, column=0, sticky=tk.W, pady=(20, 5))

        # Treeview para mostrar usuarios
        columns = ('ID', 'Nombre', 'Email')
        self.tree = ttk.Treeview(main_frame, columns=columns, show='headings', height=8)

        # Configurar encabezados
        self.tree.heading('ID', text='ID')
        self.tree.heading('Nombre', text='Nombre')
        self.tree.heading('Email', text='Email')

        # Configurar ancho de columnas
        self.tree.column('ID', width=50)
        self.tree.column('Nombre', width=200)
        self.tree.column('Email', width=200)

        self.tree.grid(row=4, column=0, columnspan=2, pady=5, sticky=(tk.W, tk.E))

        # Scrollbar para la lista
        scrollbar = ttk.Scrollbar(main_frame, orient=tk.VERTICAL, command=self.tree.yview)
        scrollbar.grid(row=4, column=2, sticky=(tk.N, tk.S))
        self.tree.configure(yscrollcommand=scrollbar.set)

        # Configurar redimensionamiento
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)

    def clear_fields(self):
        """Limpiar los campos de entrada"""
        self.name_var.set("")
        self.email_var.set("")

    def get_user_data(self):
        """Obtener datos del usuario desde los campos"""
        return {
            'name': self.name_var.get().strip(),
            'email': self.email_var.get().strip()
        }

    def update_user_list(self, users):
        """Actualizar la lista de usuarios en la interfaz"""
        # Limpiar lista actual
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Agregar usuarios
        for user in users:
            self.tree.insert('', tk.END, values=(user['id'], user['name'], user['email']))

    def get_selected_user_id(self):
        """Obtener el ID del usuario seleccionado"""
        selection = self.tree.selection()
        if selection:
            item = self.tree.item(selection[0])
            return int(item['values'][0])
        return None

    def show_message(self, title, message, type_msg="info"):
        """Mostrar mensaje al usuario"""
        if type_msg == "error":
            messagebox.showerror(title, message)
        elif type_msg == "warning":
            messagebox.showwarning(title, message)
        else:
            messagebox.showinfo(title, message)

    def bind_events(self, add_command, delete_command):
        """Vincular eventos de los botones con comandos del controlador"""
        self.add_button.config(command=add_command)
        self.delete_button.config(command=delete_command)