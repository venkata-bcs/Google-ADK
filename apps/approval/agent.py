import os
from google.adk.agents import Agent
from google.adk.tools import FunctionTool

def place_demo_order(item: str) -> dict:
    """Simulate an order; no real purchase is made."""
    if item not in {'tea','coffee'}:
        return {'error':'unknown item'}
    return {'status':'simulated','item':item}

root_agent = Agent(name='approval', model=os.getenv('ADK_MODEL','gemini-2.5-flash'), instruction='Request confirmation before a simulated order.', tools=[FunctionTool(place_demo_order, require_confirmation=True)])
