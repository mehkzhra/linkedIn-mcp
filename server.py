from fastapi import FastAPI
from mcp.server.fastmcp import FastMCP

app = FastAPI()

mcp = FastMCP("LinkedIn MCP")


@mcp.tool()
def linkedin_profile(username: str):
    """
    Fetch LinkedIn profile
    """
    return {
        "profile": f"https://linkedin.com/in/{username}"
    }


@app.get("/")
def root():
    return {"status": "running"}