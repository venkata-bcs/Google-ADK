import os
from google.adk.agents import Agent

root_agent = Agent(name='greeter', model=os.getenv('ADK_MODEL', 'gemini-2.5-flash'),
                   instruction='Greet the user in one friendly sentence.')

if __name__ == '__main__':
    print(root_agent.name)
