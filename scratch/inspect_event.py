import inspect
try:
    from google.adk.events import Event
    print("Attributes of Event:")
    print(dir(Event))
    print("\nSource code or doc of Event:")
    print(Event.__doc__)
    
    # Let's inspect print_event to see how it extracts text
    try:
        from google.adk.runners.runner import print_event
        print("\nSource code of print_event:")
        print(inspect.getsource(print_event))
    except Exception as ee:
        print("print_event inspection failed:", str(ee))
        
except Exception as e:
    print("Error during event inspection:", str(e))
