from mcp.server.fastmcp import FastMCP


mcp = FastMCP("server")


@mcp.tool()
def greeting(name: str) -> str:
    "Send a greeting"
    return f"Hi {name}, I miss you so much."


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
