def get_learning_resources(topic: str) -> dict:
    """
    Retrieves recommended learning resources, books, documentation, and tutorials for a given technology or programming topic.
    
    Args:
        topic: The name of the technology, language, or concept (e.g., 'React', 'Python', 'DSA', 'SQL').
        
    Returns:
        A dictionary containing curated lists of documentation links, recommended books, and popular tutorial platforms.
    """
    topic_clean = topic.strip().lower()
    
    # A curated registry of high-quality learning resources
    registry = {
        "react": {
            "official_docs": "https://react.dev",
            "recommended_tutorials": [
                "React Official Tutorial (https://react.dev/learn)",
                "freeCodeCamp React Course (https://www.freecodecamp.org)"
            ],
            "key_concepts": ["Components", "Hooks (useState, useEffect)", "State Management", "Virtual DOM", "Routing"]
        },
        "python": {
            "official_docs": "https://docs.python.org/3/",
            "recommended_tutorials": [
                "Python for Beginners on Real Python (https://realpython.com)",
                "Official Python Tutorial (https://docs.python.org/3/tutorial/index.html)"
            ],
            "key_concepts": ["Data Types", "Decorators", "List Comprehensions", "OOP in Python", "Concurrency (asyncio)"]
        },
        "dsa": {
            "official_docs": "https://visualgo.net/en",
            "recommended_tutorials": [
                "NeetCode (https://neetcode.io)",
                "GeeksforGeeks DSA Guide (https://www.geeksforgeeks.org/data-structures/)"
            ],
            "key_concepts": ["Arrays & Hashing", "Two Pointers", "Sliding Window", "Trees & Graphs", "Dynamic Programming"]
        },
        "sql": {
            "official_docs": "https://www.postgresql.org/docs/",
            "recommended_tutorials": [
                "SQLZoo (https://sqlzoo.net)",
                "Kaggle SQL Courses (https://www.kaggle.com/learn/intro-to-sql)"
            ],
            "key_concepts": ["SELECT statements", "Joins (INNER, LEFT, RIGHT)", "Subqueries", "Aggregations", "Indexing & Optimization"]
        },
        "machine learning": {
            "official_docs": "https://scikit-learn.org/stable/",
            "recommended_tutorials": [
                "Kaggle Intro to Machine Learning (https://www.kaggle.com/learn/intro-to-machine-learning)",
                "Fast.ai Practical Deep Learning for Coders (https://course.fast.ai)"
            ],
            "key_concepts": ["Data Preprocessing", "Supervised Learning", "Unsupervised Learning", "Model Evaluation (Precision, Recall, F1)", "Neural Networks"]
        }
    }
    
    # Simple keyword matching
    for key, data in registry.items():
        if key in topic_clean or topic_clean in key:
            return {
                "topic": topic,
                "found": True,
                "resources": data
            }
            
    # Fallback resources
    return {
        "topic": topic,
        "found": False,
        "resources": {
            "official_docs": "https://www.google.com/search?q=" + topic.replace(" ", "+") + "+official+documentation",
            "recommended_tutorials": [
                f"Search for {topic} on freeCodeCamp (https://www.freecodecamp.org)",
                f"Explore tutorials on GeeksforGeeks (https://www.geeksforgeeks.org)"
            ],
            "key_concepts": ["Basic Syntax", "Core APIs", "Best Practices", "Common Libraries"]
        }
    }
