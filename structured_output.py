def structured_output_prompt():
    prompt = '''
    Explain Python programming.

    Return the answer in JSON format with these fields:
    {
        "language": "Python",
        "type": "Programming Language",
        "uses": ["Web Development", "AI", "Automation"],
        "beginner_friendly": true
    }

    Return only valid JSON.
    '''
    print("\nSTRUCTURED OUTPUT PROMPT")
    print("------------------------")
    print(prompt)


if __name__ == "__main__":
    structured_output_prompt()
