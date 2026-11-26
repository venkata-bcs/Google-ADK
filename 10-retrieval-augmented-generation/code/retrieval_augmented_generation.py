import os
from google.adk.agents import Agent
DOCS = {'returns':'Returns are accepted within 14 days.', 'shipping':'Standard shipping takes 3 days.'}
def search_policy(topic: str) -> dict:
    """Look up a policy topic: returns or shipping."""
    topic = topic.lower().strip()
    return {'source': topic, 'text': DOCS[topic]} if topic in DOCS else {'error':'not found'}
root_agent = Agent(name='policy', model=os.getenv('ADK_MODEL','gemini-2.5-flash'), instruction='Use search_policy; cite the source key. Say unknown when missing.', tools=[search_policy])
if __name__ == '__main__':
    print(search_policy('returns'))
