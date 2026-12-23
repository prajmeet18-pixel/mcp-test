

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("MyFirstServer")

@mcp.tool()
def add (a:int,b:int)->int:
    """Add two numbers."""
    return a+b

@mcp.tool()
def greet(name:str)->str:
    """say hello to a person"""
    return f"hello,{name}!"

@mcp.tool()
def celsius_to_f (celsius:float)->float:
    """converts temp celsius to feharanit"""
    return (celsius*9/5) +32

@mcp.tool ()
def feharanit_to_C(feharanit:float)->float:
    """Converts feharanit to celsius"""
    return(feharanit -32 )*5/9


mcp.run(transport="stdio")