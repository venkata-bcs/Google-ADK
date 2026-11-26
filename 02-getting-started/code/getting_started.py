from importlib.metadata import version
from google.adk.agents import Agent

if __name__ == '__main__':
    print('ADK version:', version('google-adk'))
    print('Agent import OK')
