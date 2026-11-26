import os
from google.adk.agents import Agent
model = os.getenv('ADK_MODEL','gemini-2.5-flash')
billing = Agent(name='billing', model=model, description='Handles invoices and refunds', instruction='Explain refund policy; never issue refunds.')
tech = Agent(name='technical', model=model, description='Handles login and errors', instruction='Give safe troubleshooting steps.')
root_agent = Agent(name='support', model=model, instruction='Delegate to the appropriate specialist.', sub_agents=[billing, tech])
if __name__ == '__main__':
    print([a.name for a in root_agent.sub_agents])
