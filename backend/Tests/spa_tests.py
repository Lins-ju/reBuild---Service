from database import NonRelationalPy
from backend.SPA import SPAController as controller

# Configurando e criando o banco de dados de teste
NonRelationalPy.config.CURRENT_DB_NAME = "reBuilding_db"
NonRelationalPy.create_database("reBuilding_db")

# Criando as partições necessárias para as filas de match
NonRelationalPy.create_partition("caçambeiros_disponiveis")
NonRelationalPy.create_partition("empresas_disponiveis")

# Dados fictícios para os testes de match
id_cacambeiro_1 = "cacambeiro#1"
dados_cacambeiro_1 = {
    "user_name": "Jamerson",
    "user_type": "caçambeiro",
    "region": "Boa Viagem"
}

id_empresa_1 = "empresa#1"
dados_empresa_1 = {
    "user_name": "Construções Recife",
    "user_type": "empresa",
    "region": "Boa Viagem"  # Mesma região do Jamerson (Deve dar Match)
}

id_empresa_2 = "empresa#2"
dados_empresa_2 = {
    "user_name": "Obras Olinda",
    "user_type": "empresa",
    "region": "Olinda"      # Região diferente (Não deve dar Match)
}

print("\n--- TESTE 1: BUSCANDO MATCH COM FILA VAZIA ---")
# Tentando buscar um caçambeiro para a empresa_1 antes de salvar qualquer caçambeiro
controller.find_match_for_user_db(id_empresa_1, dados_empresa_1)

print("\n--- TESTE 2: ADICIONANDO USUÁRIO NA FILA DE DISPONÍVEIS ---")
# Colocando o Jamerson na fila de caçambeiros disponíveis
controller.set_user_as_available_db(id_cacambeiro_1, dados_cacambeiro_1)

print("\n--- TESTE 3: TENTANDO MATCH EM REGIÃO DIFERENTE (SEM SUCESSO) ---")
# Empresa_2 tenta match em Olinda, mas Jamerson está em Boa Viagem.
# Não deve dar match e a Empresa_2 deve entrar na fila de espera.
partner_nao_encontrado = controller.find_match_for_user_db(id_empresa_2, dados_empresa_2)

if not partner_nao_encontrado:
    print("Como esperado, nenhum parceiro em Olinda. Salvando empresa na fila...")
    controller.set_user_as_available_db(id_empresa_2, dados_empresa_2)


print("\n--- TESTE 4: REALIZANDO MATCH COM SUCESSO (MESMA REGIÃO) ---")
# Empresa_1 tenta match em Boa Viagem. Deve encontrar o Jamerson!
# O sistema deve unir os dois e deletar o Jamerson da partição "caçambeiros_disponiveis".
controller.find_match_for_user_db(id_empresa_1, dados_empresa_1)


# Pausas para você checar as pastas físicas criadas no seu computador antes de apagar tudo
input("\n[Aviso] Dê uma olhada nas pastas dentro de 'reBuilding_db'. Pressione Enter para limpar o banco...")

print("\n--- LIMPANDO O BANCO DE DADOS ---")
NonRelationalPy.delete_database()