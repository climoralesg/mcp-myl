from fastmcp import FastMCP
from src.tools.indexTools import handleTools

mcp = FastMCP("myl-get")

handleTools(mcp)


if __name__ == "__main__":
    try:
        mcp.run()
    except KeyboardInterrupt:
        print("\nServidor detenido.")