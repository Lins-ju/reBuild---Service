import os
import json
# Importando as funções do arquivo que você mandou (supondo que o arquivo se chame database.py)
from database import NonRelationalPy

# Nomes das partições que usaremos no banco de dados
cab_partition = "caçambeiros_disponiveis"
empresa_partition = "empresas_disponiveis"
ecoponto_partition = "ecopontos_disponiveis"

def inicializar_sistema_db():
    """Inicializa o banco de dados e cria as partições necessárias para os disponíveis."""
    NonRelationalPy.create_database("sistema_match_db")
    
    # Criando as partições (pastas) para cada tipo de usuário
    NonRelationalPy.create_partition(cab_partition)
    NonRelationalPy.create_partition(empresa_partition)
    NonRelationalPy.create_partition(ecoponto_partition)

def set_user_as_available_db(user_id: str, user_data: dict):
    """Insere um usuário no banco de dados como disponível usando a partição correta."""
    # Retirando ou mascarando a senha por segurança
    user_data["password"] = "NULL"
    
    user_type = user_data.get('user_type')
    
    # Define a partição ativa com base no tipo de usuário
    if user_type == "caçambeiro":
        NonRelationalPy.config.PARTITION_PATH = f"{NonRelationalPy.config.DB_PATH}/{cab_partition}"
    elif user_type == "empresa":
        NonRelationalPy.config.PARTITION_PATH = f"{NonRelationalPy.config.DB_PATH}/{empresa_partition}"
    elif user_type == "ecoponto":
        NonRelationalPy.config.PARTITION_PATH = f"{NonRelationalPy.config.DB_PATH}/{ecoponto_partition}"
    else:
        print(f"Tipo de usuário '{user_type}' inválido.")
        return False

    # Salva o arquivo JSON usando a função do seu banco de dados
    return NonRelationalPy.create_object(user_id, user_data)


def find_match_for_user_db(user_id: str, user_data: dict):
    """
    Busca no banco de dados um usuário disponível do tipo oposto na mesma região.
    Se encontrar, deleta o parceiro do banco (pois saíram da fila) e retorna os dados dele.
    """
    user_type = user_data.get("user_type")
    user_region = user_data.get("region")
    
    # 1. Determina qual partição do banco precisamos varrer
    if user_type == "empresa":
        target_partition = cab_partition
    elif user_type == "caçambeiro":
        target_partition = empresa_partition
    else:
        return None

    # Caminho da pasta que guarda os arquivos JSON dos rivais disponíveis
    target_path = f"{NonRelationalPy.config.DB_PATH}/{target_partition}"
    
    if not NonRelationalPy.check_if_dir_exists(target_path):
        return None

    # 2. Varre todos os arquivos .json dentro da partição oposta
    for filename in os.listdir(target_path):
        if filename.endswith(".json"):
            partner_id = filename.replace(".json", "")
            
            # Temporariamente aponta a partição para ler o objeto específico
            NonRelationalPy.config.PARTITION_PATH = target_path
            potential_partner = NonRelationalPy.get_object(partner_id)
            
            # 3. Se estiver na mesma região, deu MATCH!
            if potential_partner and potential_partner.get("region") == user_region:
                # Remove o parceiro do banco de dados (usando seu método remove_object)
                NonRelationalPy.remove_object(partner_id)
                
                print(f"🎉 MATCH REALIZADO VIA BANCO DE DADOS!")
                print(f"{user_data['user_name']} (ID: {user_id}) 🤝 {potential_partner['user_name']} (ID: {partner_id}) em {user_region}")
                return potential_partner
                
    return None