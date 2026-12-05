# Exercício 4.2 — MCP server local que consome a API (4.1)

**Aluno:** Jonas Cecilio
**Disciplina:** IDP-TD 2026
**Índice da matéria:** [jcecilio/idp-tdg](https://github.com/jcecilio/idp-tdg) · **API do 4.1:** [jcecilio/idp-4.1-api-tarefas](https://github.com/jcecilio/idp-4.1-api-tarefas)

---

## O que este projeto faz

Este projeto é um **MCP server local** que expõe tools para um agente de IA criar e listar tarefas. As tools são implementadas chamando a **API REST do Exercício 4.1** (`http://localhost:8000`).

```
Agente / LLM ──MCP──▶ servidor_mcp.py ──HTTP──▶ API 4.1
```

## Estrutura

- [servidor_mcp.py](servidor_mcp.py): MCP server com as tools `criar_tarefa` e `listar_tarefas`.
- [cliente_teste.py](cliente_teste.py): sobe o server via stdio, chama as tools e imprime o envelope JSON.
- [requirements.txt](requirements.txt): `mcp>=1.2,<2` e `httpx`.
- [`.autograde-exercise`](.autograde-exercise): contém `4.2`.

## Tools expostas

| Tool | Assinatura | O que faz |
|---|---|---|
| `criar_tarefa` | `criar_tarefa(titulo: str) -> dict` | Faz `POST /tarefas` na API e devolve a tarefa criada. |
| `listar_tarefas` | `listar_tarefas() -> list` | Faz `GET /tarefas` na API e devolve a lista. |

## Como rodar

```bash
# Terminal A: API do 4.1 (reinicie para limpar o store)
cd ~/idp-4.1-api-tarefas
.venv/bin/uvicorn app.main:app --port 8000

# Terminal B: neste repo
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python cliente_teste.py
```

## Como validar

Com a API do 4.1 no ar e o venv **ativado**, valide com o comando abaixo. O autograde roda `python cliente_teste.py`, e no macOS só existe `python` (sem o 3) dentro do venv.

```bash
source .venv/bin/activate
autograde validar 4.2
```

## Decisões e problemas encontrados

- **`mcp<2`:** o `pip install mcp` instalava a versão 2.3, que renomeou o `FastMCP` para `MCPServer` e quebra o esqueleto do tutorial. Por isso a versão ficou presa na 1.x.
- **Logs em WARNING:** o autograde junta o stderr ao stdout do `cliente_teste.py`. Os logs INFO do server (`Processing request...`) sujariam o envelope JSON.
- **`sys.executable`:** o cliente sobe o server com o mesmo Python, e o mesmo venv, em que ele próprio está rodando.
- **Leitura do resultado:** a função `_resultado` lê o `structuredContent` (SDK novo) ou o `content` (SDK antigo). Assim, `criar_resultado` sai sempre como objeto e `listar_resultado` sai sempre como lista.

## Reflexão: o que o MCP abstraiu

O MCP escondeu de quem chama todo o detalhe do HTTP: a URL `localhost:8000`, os verbos `POST` e `GET`, a rota `/tarefas`, o cabeçalho `Content-Type` e os códigos de status. Para o agente, sobra só uma ferramenta chamada `criar_tarefa(titulo)`.
