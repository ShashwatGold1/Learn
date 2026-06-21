from mcp.server.fastmcp import FastMCP

mcp = FastMCP("my-first-server")

@mcp.tool()
def say_hello(name: str) -> str:
    """Say hello to someone"""
    return f"Yo yo yo, {name}!"

@mcp.tool()
def add_number(a: float, b: float) -> str:
    """add any two number"""
    return f"The total is {a + b}!"

@mcp.tool()
def read_file(filename: str) -> str:
    """read the content of a file"""
    try:
        with open(filename, "r") as f:
            return f.read()
    except FileNotFoundError:
        return "File not found"

import requests

@mcp.tool()
def get_joke() -> str:
    """Get a random joke"""
    try:
        response = requests.get("https://official-joke-api.appspot.com/random_joke")
        data = response.json()
        return f"{data['setup']} ... {data['punchline']}"
    except Exception as e:
        return f"Error: {e}"

@mcp.tool()
def get_weather(city: str) -> str:
    """Get a Weather"""
    try:
        response = requests.get(f"https://wttr.in/{city}?format=3")
        return response.text
    except Exception as e:
        return f"Error: {e}"
        
if __name__ == "__main__":
    mcp.run()
