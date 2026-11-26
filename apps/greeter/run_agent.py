import asyncio
from pathlib import Path
from dotenv import load_dotenv
load_dotenv(Path(__file__).resolve().parents[2] / '.env')
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from agent import root_agent

async def main():
    service = InMemorySessionService()
    session = await service.create_session(app_name='greeter', user_id='learner')
    runner = Runner(agent=root_agent, app_name='greeter', session_service=service)
    message = types.Content(role='user', parts=[types.Part(text=input('You: '))])
    async for event in runner.run_async(user_id='learner', session_id=session.id, new_message=message):
        if event.is_final_response() and event.content:
            print('Agent:', ''.join(p.text or '' for p in event.content.parts or []))

if __name__ == '__main__':
    asyncio.run(main())
