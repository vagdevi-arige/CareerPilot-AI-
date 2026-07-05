from google.adk.events import Event

print("Event annotations:")
print(Event.__annotations__)

# Let's inspect get_function_calls and other methods
import inspect
for name, member in inspect.getmembers(Event):
    if name in ['is_final_response', 'message', 'node_name', 'get_function_calls']:
        print(f"\nMember: {name}")
        try:
            print(inspect.getsource(member))
        except Exception as e:
            print("Cannot get source:", str(e))
