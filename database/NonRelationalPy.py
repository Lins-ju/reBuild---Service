import os
import shutil
from pathlib import Path
import sys
import json

CURRENT_DIR = os.curdir

class _NRP_CONFIG:
    def __init__(self):
        self.CURRENT_DB_NAME = "none" # Database Name
        self.CURRENT_PRT_NAME = "none" # Partition Name
        self.DB_PATH = "none"
        self.PARTITION_PATH = "none"

config = _NRP_CONFIG()

def check_if_dir_exists(dir: str):
    return os.path.exists(dir)

def create_database():
        if config.CURRENT_DB_NAME == "none":
            print("'config.CURRENT_DB_NAME' não foi inicializado")
            print("inicialize em alguma parte do seu código escrevendo: 'config.CURRENT_DB_NAME = SEUNOMEAQUI'")
            return 0
        
        path_to_check = f"{CURRENT_DIR}/{config.CURRENT_DB_NAME}"

        if check_if_dir_exists(path_to_check) == False:
            config.DB_PATH = f"{CURRENT_DIR}/{config.CURRENT_DB_NAME}"
            os.mkdir(config.DB_PATH)
            print("Banco de dados CRIADO com sucesso!")
            return True
        
        print("Banco de dados já CRIADO")
        print("Mude o nome da database usando 'config.CURRENT_DB_NAME = 'SEUNOMEAQUI'' em alguma parte do seu código")
        return False

def create_partition(prt_name: str):
    if check_if_dir_exists(config.DB_PATH) == True:
        config.CURRENT_PRT_NAME = prt_name
        config.PARTITION_PATH = f"{config.DB_PATH}/{config.CURRENT_PRT_NAME}"
        os.mkdir(config.PARTITION_PATH)
        print("Partição CRIADA com sucesso!")
        return True
    
    print("Partição NÃO foi criada")
    return False


def delete_database():
    if check_if_dir_exists(config.DB_PATH) == True:
        shutil.rmtree(config.DB_PATH)
        
        if check_if_dir_exists(config.DB_PATH) == False:
            print("Banco de dados deletado com sucesso!")
            return True
        
        print("Banco de dados NÃO foi deletada")
        return False
    
    print("O Banco de dados NÃO existe")
    return False

def create_object(object_id, json_data: json):
    if check_if_dir_exists(config.DB_PATH) == True: # Check if Database exists
        print(config.PARTITION_PATH)
        if check_if_dir_exists(config.DB_PATH) == True:
            with open(f"{config.PARTITION_PATH}/{object_id}.json", "w") as file:
                json.dump(json_data, file)
                return True
            
        print("Partição não existe")
        return False
    
    print(config.PARTITION_PATH)
    print("Banco de dados does not exist.")
    return False

def update_object(object_id, data_to_update: object):
    if isinstance(data_to_update, dict) == False:
        print("Dados passados não são do tipo correto: Use uma 'dict' (dictionary)")
        return False

    path_to_check = f"{config.PARTITION_PATH}/{object_id}.json"
    file_dict = {}

    if check_if_dir_exists(path_to_check) == True:
        with open(path_to_check, "r") as file_read:
            file_dict = json.load(file_read)
            file_dict.update(data_to_update)
        
        with open(path_to_check, "w") as file_update:
            json.dump(file_dict, file_update)
        
        print("Objeto ATUALIZADO com sucesso!")
        

def remove_object(object_id):
    path_to_check = f"{config.PARTITION_PATH}/{object_id}.json"

    if check_if_dir_exists(path_to_check) == True:
        os.remove(path_to_check)
        if check_if_dir_exists(path_to_check) == False:
            print("Objeto DELETADO com sucesso!")
            return True
    
    print(f"O objeto com nome {object_id} não existe")
    return False

def get_object(object_id):
    path_to_check = f"{config.PARTITION_PATH}/{object_id}.json"

    if check_if_dir_exists(path_to_check) == True:
        with open(path_to_check, "r") as file:
            return file.read()
        
    print(f"Objeto com nome {object_id} NÃO foi achado")
    return False