from google.adk.events import Event
import inspect

print("Event.message getter source:")
try:
    print(inspect.getsource(Event.message.fget))
except Exception as e:
    print(str(e))

print("\nEvent.content getter source:")
try:
    print(inspect.getsource(Event.content.fget))
except Exception as e:
    print(str(e))
