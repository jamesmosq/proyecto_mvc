class UserModel:
    def __init__(self):
        self.users = []

    def add_user(self, name, email):
        """Agregar un usuario a la lista"""
        if name and email:
            user = {
                'id': len(self.users) + 1,
                'name': name,
                'email': email
            }
            self.users.append(user)
            return True
        return False

    def get_all_users(self):
        """Obtener todos los usuarios"""
        return self.users

    def delete_user(self, user_id):
        """Eliminar un usuario por ID"""
        self.users = [user for user in self.users if user['id'] != user_id]

    def get_user_by_id(self, user_id):
        """Obtener un usuario específico por ID"""
        for user in self.users:
            if user['id'] == user_id:
                return user
        return None