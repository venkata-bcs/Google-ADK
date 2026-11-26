import os
from google.adk.agents import Agent
from google.adk.tools import FunctionTool
model = os.getenv('ADK_MODEL','gemini-2.5-flash')
def status(order_id: str) -> dict:
    """Look up a public simulated training order."""
    orders={'A1':'ready','A2':'preparing'}
    return {'status':orders[order_id]} if order_id in orders else {'error':'not found'}
def request_refund(order_id: str) -> dict:
    """Simulate a refund request; never transfer money."""
    return {'status':'simulated request','order_id':order_id} if order_id in {'A1','A2'} else {'error':'not found'}
orders=Agent(name='orders',model=model,description='Order status lookup',instruction='Use status for order lookups.',tools=[status])
billing=Agent(name='billing',model=model,description='Refund questions',instruction='Only simulate refunds with confirmation.',tools=[FunctionTool(request_refund,require_confirmation=True)])
root_agent=Agent(name='capstone',model=model,instruction='Route order and refund questions to specialists. No real transactions.',sub_agents=[orders,billing])
