import requests
import json

#URL da base da API
BASE_URL = "http://127.0.0.1:8000"

def formatar_json(data):
    """Helper para imprimir JSON formatado."""
    return json.dumps(data, indent=2, ensure_ascii=False)

def verificar_api_online():
    """Verifica o endpoint raiz da API."""
    print("--- 1. Testando conexão com a API... ---")
    try:
        response = requests.get(BASE_URL)
        response.raise_for_status() #Garantindo que a resposta foi 200 (OK)
        
        print(f"Status: {response.status_code} OK")
        print(formatar_json(response.json()))
        return True
            
    except requests.exceptions.RequestException as e:
        print(f"\n*** ERRO ao conectar em {BASE_URL} ***")
        print(f"Detalhe: {e}")
        print("Por favor, verifique se o servidor (Terminal 1) está rodando.")
        return False

def listar_todas_as_tarefas():
    """Busca a lista de todas as tarefas."""
    print("\n--- 2. GET /tarefas/ (Listando) ---")
    try:
        response = requests.get(f"{BASE_URL}/tarefas/")
        response.raise_for_status()
        
        tarefas = response.json()
        print(f"Total de tarefas: {len(tarefas)}")
        print(formatar_json(tarefas))
        
    except requests.exceptions.RequestException as e:
        print(f"Erro no GET: {e}")

def criar_nova_tarefa():
    """Cria uma nova tarefa via POST."""
    print("\n--- 3. POST /tarefas/ (Criando) ---")
    
    nova_tarefa_dados = {
        "titulo": "Entregar o Mini Projeto",
        "descricao": "Fazer o commit e enviar o link no GitHub",
    }
    
    try:
        response = requests.post(f"{BASE_URL}/tarefas/", json=nova_tarefa_dados)
        response.raise_for_status() #Vai lançar uma "exceção" se aparecer um erro caso não for 201 (Created)
        
        tarefa_criada = response.json()
        print("Resposta do POST (Tarefa Criada):")
        print(formatar_json(tarefa_criada))
        
        return tarefa_criada.get("id")
        
    except requests.exceptions.RequestException as e:
        print(f"Erro no POST: {e}")

def buscar_tarefa_especifica(tarefa_id):
    """Busca uma tarefa pelo seu ID."""
    if not tarefa_id:
        return
    
    print(f"\n--- 4. GET /tarefas/{tarefa_id} (Buscando ID) ---")
    
    try:
        response = requests.get(f"{BASE_URL}/tarefas/{tarefa_id}")
        response.raise_for_status()
        
        tarefa = response.json()
        print("Resposta do GET (ID Específico):")
        print(formatar_json(tarefa))
        
    except requests.exceptions.RequestException as e:
        print(f"Erro no GET (ID: {tarefa_id}): {e}")

#Ponto de entrada principal
if __name__ == "__main__":
    
    if not verificar_api_online():
        exit(1) 
    
    listar_todas_as_tarefas()
    
    novo_id = criar_nova_tarefa()
    
    listar_todas_as_tarefas()
    
    buscar_tarefa_especifica(novo_id)