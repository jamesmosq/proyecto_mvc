from models.user_model import UserModel
from views.user_view import UserView


class UserController:
    def __init__(self, root):
        self.model = UserModel()
        self.view = UserView(root)

        # Vincular eventos de la vista con métodos del controlador
        self.view.bind_events(self.add_user, self.delete_user)

        # Inicializar vista
        self.refresh_view()

    def add_user(self):
        """Agregar un nuevo usuario"""
        user_data = self.view.get_user_data()

        # Validaciones
        if not user_data['name']:
            self.view.show_message("Error", "El nombre es obligatorio", "error")
            return

        if not user_data['email']:
            self.view.show_message("Error", "El email es obligatorio", "error")
            return

        if '@' not in user_data['email']:
            self.view.show_message("Error", "Email no válido", "error")
            return

        # Agregar usuario al modelo
        success = self.model.add_user(user_data['name'], user_data['email'])

        if success:
            self.view.show_message("Éxito", "Usuario agregado correctamente")
            self.view.clear_fields()
            self.refresh_view()
        else:
            self.view.show_message("Error", "No se pudo agregar el usuario", "error")

    def delete_user(self):
        """Eliminar el usuario seleccionado"""
        user_id = self.view.get_selected_user_id()

        if user_id is None:
            self.view.show_message("Advertencia", "Selecciona un usuario para eliminar", "warning")
            return

        # Confirmar eliminación
        user = self.model.get_user_by_id(user_id)
        if user:
            import tkinter.messagebox as msgbox
            confirm = msgbox.askyesno("Confirmar", f"¿Eliminar usuario '{user['name']}'?")
            if confirm:
                self.model.delete_user(user_id)
                self.view.show_message("Éxito", "Usuario eliminado correctamente")
                self.refresh_view()

    def refresh_view(self):
        """Actualizar la vista con los datos del modelo"""
        users = self.model.get_all_users()
        self.view.update_user_list(users)