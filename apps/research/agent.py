import os
from google.adk.agents import Agent, ParallelAgent, SequentialAgent
model = os.getenv('ADK_MODEL','gemini-2.5-flash')
def facts(topic: str) -> dict:
    """Return supplied training facts about tea or coffee."""
    data={'tea':'Tea is made from Camellia sinensis.', 'coffee':'Coffee is made from roasted coffee seeds.'}
    return {'source':topic,'text':data.get(topic,'No training fact available')}
a = Agent(name='tea_researcher',model=model,instruction='Retrieve tea facts.',tools=[facts],output_key='tea_notes')
b = Agent(name='coffee_researcher',model=model,instruction='Retrieve coffee facts.',tools=[facts],output_key='coffee_notes')
research = ParallelAgent(name='research',sub_agents=[a,b])
summary = Agent(name='summary',model=model,instruction='Compare notes {tea_notes} and {coffee_notes}; do not invent sources.')
root_agent = SequentialAgent(name='research_assistant',sub_agents=[research,summary])
