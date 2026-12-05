# servidor_mcp.py
import logging

import httpx
from mcp.server.fastmcp import FastMCP

API = "http://localhost:8000"
# Logs em WARNING: o autograde junta o stderr ao stdout do cliente_teste.py,
# e logs INFO ("Processing request...") sujariam o envelope JSON.
mcp = FastMCP("tarefas-mcp", log_level="WARNING")
logging.getLogger("httpx").setLevel(logging.WARNING)


@mcp.tool()
def criar_tarefa(titulo: str) -> dict:
    """Cria uma tarefa na API e devolve o objeto criado."""
    resp = httpx.post(f"{API}/tarefas", json={"titulo": titulo}, timeout=10)
    resp.raise_for_status()
    return resp.json()


@mcp.tool()
def listar_tarefas() -> list:
    """Lista todas as tarefas da API."""
    resp = httpx.get(f"{API}/tarefas", timeout=10)
    resp.raise_for_status()
    return resp.json()


if __name__ == "__main__":
    mcp.run()  # transporte stdio por padrão
