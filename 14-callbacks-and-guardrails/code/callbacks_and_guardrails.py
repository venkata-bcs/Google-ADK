import os
from google.adk.agents import Agent
from google.adk.tools.base_tool import BaseTool
from google.adk.tools.tool_context import ToolContext

def lookup(order_id: str) -> dict:
    """Look up a training order."""
    return {'order_id':order_id, 'status':'ready'}

def guard(tool: BaseTool, args: dict, tool_context: ToolContext):
    if tool.name == 'lookup' and args.get('order_id') != 'A1':
        return {'error':'not authorized'}
    return None

root_agent = Agent(name='guarded', model=os.getenv('ADK_MODEL','gemini-2.5-flash'), instruction='Look up only demo order A1.', tools=[lookup], before_tool_callback=guard)
if __name__ == '__main__':
    print(root_agent.name)
