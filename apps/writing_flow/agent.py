import os
from google.adk.agents import Agent, SequentialAgent, ParallelAgent, LoopAgent
model = os.getenv('ADK_MODEL','gemini-2.5-flash')
writer = Agent(name='writer', model=model, instruction='Draft a short answer.', output_key='draft')
reviewer = Agent(name='reviewer', model=model, instruction='Review this draft: {draft}')
root_agent = SequentialAgent(name='writing_flow', sub_agents=[writer, reviewer])
if __name__ == '__main__':
    print([a.name for a in root_agent.sub_agents])
