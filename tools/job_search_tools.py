def search_internship_listings(role: str, location: str = "Remote") -> list:
    """
    Searches a database of internship listings matching the specified role/keywords and location.
    
    Args:
        role: The tech role or keyword to search for (e.g., 'Frontend', 'Backend', 'Machine Learning').
        location: The target location (default is 'Remote').
        
    Returns:
        A list of matching internship dictionaries containing company, title, location, requirements, and application link.
    """
    role_clean = role.strip().lower()
    loc_clean = location.strip().lower()
    
    # Static database of realistic tech internship listings
    mock_listings = [
        {
            "company": "Google",
            "title": "Software Engineering Intern, BS",
            "location": "Sunnyvale, CA",
            "requirements": ["Currently pursuing a BS in Computer Science", "Experience in C++, Java, or Python", "Understanding of DSA"],
            "url": "https://careers.google.com"
        },
        {
            "company": "Microsoft",
            "title": "Software Engineering Intern",
            "location": "Redmond, WA",
            "requirements": ["Pursuing a degree in CS or related field", "Solid coding skills in C# or C++", "Strong problem-solving"],
            "url": "https://careers.microsoft.com"
        },
        {
            "company": "Stripe",
            "title": "Frontend Engineering Intern",
            "location": "Remote",
            "requirements": ["Experience with React/JavaScript", "Familiarity with CSS layouts and web standards", "Good UI/UX sense"],
            "url": "https://stripe.com/jobs"
        },
        {
            "company": "Meta",
            "title": "Data Engineering Intern",
            "location": "Seattle, WA",
            "requirements": ["Experience with SQL queries", "Python or Java programming", "Familiarity with data warehousing"],
            "url": "https://metacareers.com"
        },
        {
            "company": "Hugging Face",
            "title": "Machine Learning Intern",
            "location": "Remote",
            "requirements": ["Experience with PyTorch or JAX", "Familiarity with Hugging Face Transformers", "Strong math foundation"],
            "url": "https://huggingface.co/jobs"
        },
        {
            "company": "Amazon",
            "title": "Software Development Engineer Intern",
            "location": "Bangalore, India",
            "requirements": ["Currently pursuing BTech/MTech in CS", "Understanding of Object-Oriented Design", "DSA proficiency"],
            "url": "https://amazon.jobs"
        },
        {
            "company": "Airbnb",
            "title": "Backend Engineering Intern",
            "location": "Remote",
            "requirements": ["Experience with Ruby, Java, or Python", "Basic database knowledge (SQL/NoSQL)", "Understanding of REST APIs"],
            "url": "https://careers.airbnb.com"
        }
    ]
    
    results = []
    for item in mock_listings:
        # Match role keywords
        role_matches = (
            role_clean in item["title"].lower() or 
            role_clean in item["company"].lower() or
            any(role_clean in req.lower() for req in item["requirements"])
        )
        
        # Match location keywords
        location_matches = (
            loc_clean == "any" or
            loc_clean in item["location"].lower() or
            (loc_clean == "remote" and "remote" in item["location"].lower())
        )
        
        if role_matches and location_matches:
            results.append(item)
            
    # If no matches, return a default helpful suggestion list
    if not results:
        return [
            {
                "company": "General Finder",
                "title": f"No direct matches found for '{role}' in '{location}'.",
                "location": "Multiple Locations",
                "requirements": [f"Try searching wider keywords or check careers portals at tech firms."],
                "url": "https://www.linkedin.com/jobs"
            }
        ]
        
    return results
