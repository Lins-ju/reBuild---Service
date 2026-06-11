from database import NonRelationalPy
from backend.Auth import AuthController as controller

NonRelationalPy.config.CURRENT_DB_NAME = "reBuilding_db"

NonRelationalPy.create_database("reBuilding_db")
NonRelationalPy.create_partition("auth")

user_name_t_1 = "user#1"
password_t_1 = "hash#1"

user_name_t_2 = "user#2"
password_t_2 = "hash#2"

# LOGANDO COM USUÁRIO EXISTENTE
controller.register_user(user_name_t_1, password_t_1)
controller.login_user(user_name_t_1, password_t_1)

# LOGANDO COM USUÁRIO INEXISTENTE
controller.login_user(user_name_t_2, password_t_2)

# TENTANDO REGISTRAR O MESMO USUÁRIO 2 VEZES
controller.register_user(user_name_t_2, password_t_2)
controller.register_user(user_name_t_2, password_t_2)
controller.register_user(user_name_t_2, password_t_2)

controller.update_user_password(user_name_t_1, password_t_1, "new_password")

input("Waiting press to delete first user...")
controller.remove_user(user_name_t_1, "new_password")

input("Waiting press to delete database...")

NonRelationalPy.delete_database()