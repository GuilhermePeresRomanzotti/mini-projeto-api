from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List

#Modelo da Tarefa
# O Pydantic vai ajudar a validar os dados que chegam na API
class Tarefa(BaseModel):
    id: Optional[int] = None # O ID é opcional, o servidor vai cuidar disso
    titulo: str
    descricao: Optional[str] = None
    concluida: bool = False

#Iniciando o App
app = FastAPI()

#O "banco de dados" (um dicionário simples)
# Os dados somem se o servidor parar infelizmente.
db_tarefas = {
    1: Tarefa(id=1, titulo="Aprender FastAPI", descricao="Estudar a documentação.", concluida=True),
    2: Tarefa(id=2, titulo="Criar o cliente", descricao="Implementar client/main.py.", concluida=False),
}
#Contador pra gerar os novos IDs
proximo_id = 3


#endpoints

#só pra testar se a API está no ar
@app.get("/")
def read_root():
    return {"message": "API de Tarefas - Projeto Fatec"}

#Criar tarefa (POST)
@app.post("/tarefas/", response_model=Tarefa, status_code=201)
def criar_tarefa(tarefa: Tarefa):
    global proximo_id
    
    tarefa.id = proximo_id
    db_tarefas[proximo_id] = tarefa
    proximo_id += 1
    
    return tarefa

#listando todas as tarefas (GET)
@app.get("/tarefas/", response_model=List[Tarefa])
def listar_tarefas():
    # Retorna vai retornar só a lista de tarefas
    return list(db_tarefas.values())

#Pegar uma tarefa pelo ID (GET com ID)
@app.get("/tarefas/{tarefa_id}", response_model=Tarefa)
def obter_tarefa(tarefa_id: int):
    if tarefa_id not in db_tarefas:
        #Se não achar o ID, retorna um erro 404 (Não Encontrado)
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return db_tarefas[tarefa_id]

#atualizar uma tarefa (PUT)
@app.put("/tarefas/{tarefa_id}", response_model=Tarefa)
def atualizar_tarefa(tarefa_id: int, tarefa_atualizada: Tarefa):
    if tarefa_id not in db_tarefas:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    
    tarefa_atualizada.id = tarefa_id
    db_tarefas[tarefa_id] = tarefa_atualizada
    return tarefa_atualizada

#deletar uma tarefa (DELETE)
@app.delete("/tarefas/{tarefa_id}", status_code=204)
def deletar_tarefa(tarefa_id: int):
    if tarefa_id not in db_tarefas:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    
    del db_tarefas[tarefa_id]
    
    #Status 204 (No Content) não retorna nada
    return