from fastmcp import FastMCP
from fastmcp.server.auth.providers.github import GitHubProvider

# Create a GitHub OAuth provider
# auth = GitHubProvider(
#     client_id="Ov23libLnH7yPpV4bDqO",         # Your GitHub Client ID
#     client_secret="e4ca96416496da6dfc84650baa48decf8386d4f6",  # Your GitHub Secret
#     base_url="http://127.0.0.1:8000"         # Your server base URL
# )

# Create FastMCP app with GitHub OAuth
app = FastMCP(
    name="fastmcp-demo",
    auth=auth
)

# Example tools
@app.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@app.tool()
def echo(text: str) -> str:
    """Return the same text"""
    return text

# Optional: a tool to verify logged-in user
# @app.tool()
# async def whoami() -> dict:
#     """Return GitHub user info"""
#     from fastmcp.server.dependencies import get_access_token
#     token = get_access_token()
#     return {
#         "login": token.claims.get("login"),
#         "name": token.claims.get("name"),
#         "email": token.claims.get("email")
#     }

if __name__ == "__main__":
    app.run(transport="http", host="127.0.0.1", port=8000)
