"""API REST de tarefas (backend de uma TODO list) — Exercício 4.1.

Contrato (tutorial_4.1.md, seção 3):
- GET  /health          -> 200 {"status": "ok"}
- POST /tarefas         -> 201 {"id", "titulo", "concluida": false}
- GET  /tarefas         -> 200 [tarefas]
- GET  /tarefas/{id}    -> 200 tarefa | 404
- PUT  /tarefas/{id}    -> 200 tarefa atualizada | 404

O armazenamento é um dict em memória: zera quando o processo reinicia, e o
primeiro POST sempre cria a tarefa de id=1.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="API de tarefas", version="1.0.0")

# Store em memória. Zera quando o processo reinicia.
_tarefas: dict[int, dict] = {}
_proximo_id = 1


class TarefaIn(BaseModel):
    titulo: str


class TarefaUpdate(BaseModel):
    titulo: str
    concluida: bool


def _buscar(tarefa_id: int) -> dict:
    """Devolve a tarefa ou levanta 404 se o id não existir."""
    tarefa = _tarefas.get(tarefa_id)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return tarefa


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/tarefas", status_code=201)
def criar(tarefa: TarefaIn):
    global _proximo_id
    nova = {"id": _proximo_id, "titulo": tarefa.titulo, "concluida": False}
    _tarefas[_proximo_id] = nova
    _proximo_id += 1
    return nova


@app.get("/tarefas")
def listar():
    return list(_tarefas.values())


@app.get("/tarefas/{tarefa_id}")
def ler(tarefa_id: int):
    return _buscar(tarefa_id)


@app.put("/tarefas/{tarefa_id}")
def atualizar(tarefa_id: int, dados: TarefaUpdate):
    tarefa = _buscar(tarefa_id)
    tarefa["titulo"] = dados.titulo
    tarefa["concluida"] = dados.concluida
    return tarefa
