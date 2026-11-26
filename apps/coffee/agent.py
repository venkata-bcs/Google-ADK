import os
from google.adk.agents import Agent, SequentialAgent
model = os.getenv('ADK_MODEL','gemini-2.5-flash')
order = Agent(name='order', model=model, instruction='Extract tea or coffee and quantity; ask for missing details.',output_key='order_text')
def quote(item: str, quantity: int) -> dict:
    """Calculate a quote for demo drinks."""
    prices = {'tea':20,'coffee':40}
    if item not in prices or quantity < 1 or quantity > 20:
        return {'error':'invalid order'}
    return {'total':prices[item]*quantity}
bill = Agent(name='billing',model=model,instruction='Read {order_text}; use quote if item and quantity are valid. Otherwise request details. No purchase.',tools=[quote])
root_agent = SequentialAgent(name='coffee_shop',sub_agents=[order,bill])
