from google.adk.agents import Agent
import os

def multiply(a: int, b: int) -> dict:
    """Multiply two integers and return the result."""
    return {'result': a * b}

root_agent = Agent(name='calculator', model=os.getenv('ADK_MODEL','gemini-2.5-flash'),
                   instruction='Use multiply for multiplication questions.', tools=[multiply])
if __name__ == '__main__':
    print(multiply(6, 7))
