from fastmcp import FastMCP
import random
import json

mcp = FastMCP('simple calculator server')

@mcp.tool()
def add(a: int, b: int) -> int:
    '''add two numbers together'''
    return a+b


@mcp.tool()
def random_number(min_val:int = 1, max_val: int = 100) -> int:
    '''generate a random number within the given range'''

    return random.randint(min_val, max_val)

@mcp.resource('info://server')
def server_info()->str:
    '''get information about this server'''
    info = {
        'name': 'simple calculator server',
        'version':'1.0.0',
        'description':'a basic MCP server with math tools',
        'tools':['add','random_number'],
        'author':'Monish05'
    }
    return json.dumps(info,indent=2)

if __name__ == "__main__":
    mcp.run(transport='http',host='0.0.0.0',port=8000)
