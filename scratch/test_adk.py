import asyncio
try:
    from google.adk import Agent
    from google.adk.runners import InMemoryRunner
    print("Successfully imported Agent and InMemoryRunner!")
except Exception as e:
    print("Import error:", str(e))
