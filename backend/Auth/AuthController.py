from database import NonRelationalPy
import uuid
import json

def register_user(user_name: str, password: str):
    try:
        # user_name seria reconhecido como o ID do objeto
        user_uuid = str(uuid.uuid4())

        if NonRelationalPy.get_object(user_name) is False:
            data_to_save = {
                "user_uuid": user_uuid,
                "password": password
            }

            if NonRelationalPy.create_object(user_name, data_to_save) is True:
                print("Usuário criado com sucesso!")
                return True

            print("Erro na criação de usuário")
            return False

        print("Usuário já criado!")
        return False
    
    except Exception as ex:
        print("Erro com exceção: ")
        print(ex)

def login_user(user_name: str, password: str):
    try:
        user_content = NonRelationalPy.get_object(user_name)
        # o banco de dados retorna o conteúdo RAW do arquivo. Precisamos fazer o casting usando a biblioteca "json"

        if user_content is not False:
            if user_content["password"] == password:
                print("Usuário logado com sucesso!")
                return user_content["user_uuid"]
            
        print("Erro de autenticação. Certifique-se que o usuário já existe")
    
    except Exception as ex:
        print("Erro com exceção: ")
        print(ex)

def update_user_password(user_name: str, old_password: str, new_password: str):
    try:
        user_data = NonRelationalPy.get_object(user_name)

        if user_data is not False:
            if user_data["password"] == old_password:
                data_to_update = {
                    "password": new_password
                }

                NonRelationalPy.update_object(user_name, data_to_update)
        print("Usuário NÃO Existe!")    

    except Exception as ex:
        print("Erro com exceção: ")
        print(ex)

def remove_user(user_name: str, password: str):
    try:
        user_data = NonRelationalPy.get_object(user_name)

        if user_data is not False:
            if user_data["password"] == password:
                NonRelationalPy.remove_object(user_name)
                print("Usuário removido com sucesso")

            print("Autenticação falhou!")
        
        print("Usuário não existe!")
    except Exception as ex:
        print("Erro com exceção: ")
        print(ex)