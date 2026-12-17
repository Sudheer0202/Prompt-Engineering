def prompt_comparison():
    basic_prompt = '''
    Explain Machine Learning.
    '''

    improved_prompt = '''
    Explain Machine Learning to a beginner.

    Include:
    1. A simple definition.
    2. How Machine Learning works.
    3. Three real-world examples.
    4. One practical example.

    Use simple English and clear explanations.
    '''

    print("\nPROMPT COMPARISON")
    print("=================")

    print("\nBASIC PROMPT")
    print("------------")
    print(basic_prompt)

    print("\nIMPROVED PROMPT")
    print("---------------")
    print(improved_prompt)


if __name__ == "__main__":
    prompt_comparison()
