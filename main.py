import random
from fastmcp import FastMCP

mcp = FastMCP(name="Demo Server")

@mcp.tool
def roll_Dice(n_dice: int, int = 1) -> list[int]:
    """Roll n dice with the given number of sides."""
    return [random.randint(1, 6) for _ in range(n_dice)]

@mcp.tool
def add_number(a:float, b:float) -> float:
   """Add two numbers together."""
   return a + b

if __name__ == "__main__":
    mcp.run()
