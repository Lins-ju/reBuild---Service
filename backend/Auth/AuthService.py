import AuthController

def register(data: dict):
    AuthController.register_user(data.user_name, data.password)

def login(data: dict):
    AuthController.login_user(data.user_name, data.password)