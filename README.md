# Exercício 4.1 — API REST de uma aplicação de TODO list (POST/GET/PUT)

**Aluno:** Andrei Rodrigues
**Disciplina:** IDP-TD 2026 — Governo Digital e Transformação de Serviços Públicos
**Framework usado:** FastAPI + Uvicorn

---

## O que esta API faz

API REST que serve de **backend de uma aplicação de TODO list** — gerencia
**tarefas** (`{id, titulo, concluida}`), com armazenamento em memória, rodando em
`http://localhost:8000`. Implementa POST (criar), GET (ler) e PUT (atualizar),
seguindo o contrato do
[tutorial_4.1.md](https://github.com/alexlopespereira/idp_governodigital/blob/main/exercicios/tutorial_4.1.md).

## Estrutura

- [app/main.py](app/main.py) — implementação da API
- [app/\_\_init\_\_.py](app/__init__.py) — marca `app` como pacote Python
- [requirements.txt](requirements.txt) — dependências (`fastapi`, `uvicorn`)
- [`.autograde-exercise`](.autograde-exercise) — marcador do autograder (conteúdo: `4.1`)

## Como rodar

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --port 8000
```

## Como validar

Com a API rodando (recém-reiniciada, store vazio), em outro terminal dentro do repo:

```bash
autograde validar 4.1
```

## Endpoints

| Método | Rota | Descrição |
|---|---|---|
| GET | `/health` | liveness — `{"status":"ok"}` |
| POST | `/tarefas` | cria tarefa a partir de `{"titulo": "..."}`; responde `201` |
| GET | `/tarefas/{id}` | lê uma tarefa (`404` se não existe) |
| GET | `/tarefas` | lista todas |
| PUT | `/tarefas/{id}` | atualiza `titulo` e `concluida` (`404` se não existe) |

## Decisões de implementação

- **FastAPI**, porque valida o corpo da requisição pelos modelos Pydantic: um
  `POST` sem `titulo` ou um `PUT` sem `concluida` booleano recebe `422` sem código
  extra, e a documentação interativa fica em `http://localhost:8000/docs`.
- **Store em memória** (`dict[int, dict]`) com contador `_proximo_id` começando
  em `1`. Ele zera quando o processo reinicia, como pede o contrato: o primeiro
  `POST` depois de subir a API sempre cria a tarefa `id=1`.
- **404 num lugar só:** a função `_buscar` levanta `HTTPException(404)` quando o
  `id` não existe, e é usada tanto pelo `GET /tarefas/{id}` quanto pelo `PUT`.
- **PUT substitui `titulo` e `concluida`** e devolve a tarefa já atualizada; o
  `id` nunca muda.
- **Teste manual antes da entrega:** a sequência de `curl` do autograder
  (health, POST, GET, PUT), mais os casos de `404` no GET e no PUT, foi
  executada contra a API recém-iniciada e devolveu exatamente as respostas do
  contrato.
