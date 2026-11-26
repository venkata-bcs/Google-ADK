import asyncio
from pathlib import Path
from google.adk.sessions import DatabaseSessionService

async def main():
    db = Path('training_sessions.db').resolve()
    service = DatabaseSessionService(db_url=f'sqlite+aiosqlite:///{db.as_posix()}')
    session = await service.create_session(app_name='course', user_id='u1', state={'topic':'tools'})
    saved = await service.get_session(app_name='course', user_id='u1', session_id=session.id)
    print(saved.state['topic'])

if __name__ == '__main__':
    asyncio.run(main())
