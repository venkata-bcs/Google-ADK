import asyncio
from google.adk.sessions import InMemorySessionService

async def main():
    service = InMemorySessionService()
    session = await service.create_session(app_name='shop', user_id='u1', state={'item':'tea'})
    print(session.state['item'])

if __name__ == '__main__':
    asyncio.run(main())
