import os, sys
from pathlib import Path
from google.adk.agents import Agent
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters
server = Path(__file__).resolve().parents[2] / '11-mcp-and-a2a/code/mcp_and_a2a.py'
tools = MCPToolset(connection_params=StdioConnectionParams(server_params=StdioServerParameters(command=sys.executable,args=[str(server),'--serve'])),tool_filter=['stock'])
root_agent = Agent(name='inventory', model=os.getenv('ADK_MODEL','gemini-2.5-flash'), instruction='Use stock to check demo inventory.',tools=[tools])
