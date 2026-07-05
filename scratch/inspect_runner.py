import inspect
from google.adk.runners import InMemoryRunner

print("Docstring:")
print(InMemoryRunner.run_debug.__doc__)

try:
    print("\nSource Code:")
    print(inspect.getsource(InMemoryRunner.run_debug))
except Exception as e:
    print("Could not get source code:", str(e))
