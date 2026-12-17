def chain_of_thought_prompt():
    prompt = '''
    A shopkeeper buys a product for Rs. 500.
    He sells it for Rs. 650.

    Calculate:
    1. The profit.
    2. The profit percentage.

    Explain the solution clearly, step by step.
    '''
    print("\nCHAIN-OF-THOUGHT PROMPT")
    print("-----------------------")
    print(prompt)


if __name__ == "__main__":
    chain_of_thought_prompt()
