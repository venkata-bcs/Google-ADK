from mcp.server.fastmcp import FastMCP
server = FastMCP('training-inventory')
@server.tool()
def stock(item: str) -> int:
    """Return training inventory for an item."""
    return {'tea': 3, 'coffee': 5}.get(item, 0)
if __name__ == '__main__':
    import sys
    if '--serve' in sys.argv:
        server.run(transport='stdio')
    else:
        print(stock('tea'))
