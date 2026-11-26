import os
from google.adk.agents import Agent
from google.adk.tools import ToolContext

def add_item(item: str, tool_context: ToolContext) -> dict:
    """Add a training item to the session cart."""
    cart = list(tool_context.state.get('cart', []))
    if item not in {'tea','coffee'}:
        return {'error':'unknown item'}
    cart.append(item)
    tool_context.state['cart'] = cart
    return {'cart':cart}

root_agent = Agent(name='shop',model=os.getenv('ADK_MODEL','gemini-2.5-flash'),instruction='Use add_item to add tea or coffee; do not charge money.',tools=[add_item])
