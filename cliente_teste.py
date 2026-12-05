# cliente_teste.py
import asyncio
import json
import os
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

AQUI = os.path.dirname(os.path.abspath(__file__))


def _resultado(res):
    """Extrai o valor devolvido pela tool, independente da versão do SDK.

    Versões novas preenchem `structuredContent` (listas vêm em {"result": [...]});
    versões antigas só mandam `content` com um TextContent por item.
    """
    if res.isError:
        textos = " ".join(getattr(c, "text", "") for c in res.content)
        raise RuntimeError(f"tool falhou: {textos}")
    sc = getattr(res, "structuredContent", None)
    if sc is not None:
        return sc["result"] if set(sc) == {"result"} else sc
    itens = [json.loads(c.text) for c in res.content]
    return itens[0] if len(itens) == 1 else itens


async def main() -> dict:
    # sys.executable: sobe o server com o mesmo Python (e venv) deste cliente.
    params = StdioServerParameters(
        command=sys.executable,
        args=[os.path.join(AQUI, "servidor_mcp.py")],
    )
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            nomes = [t.name for t in tools.tools]

            criar = await session.call_tool("criar_tarefa", {"titulo": "tarefa via mcp"})
            listar = await session.call_tool("listar_tarefas", {})

            listar_resultado = _resultado(listar)
            if isinstance(listar_resultado, dict):
                listar_resultado = [listar_resultado]

            return {
                "tools": nomes,
                "criar_resultado": _resultado(criar),
                "listar_resultado": listar_resultado,
            }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(main()), ensure_ascii=False))
