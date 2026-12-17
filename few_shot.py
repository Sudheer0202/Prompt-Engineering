def few_shot_prompt():
    prompt = '''
    Classify the sentiment of the following sentences.

    Example 1:
    Text: I love this product.
    Sentiment: Positive

    Example 2:
    Text: This service is terrible.
    Sentiment: Negative

    Now classify:
    Text: The movie was amazing and enjoyable.
    Sentiment:
    '''
    print("\nFEW-SHOT PROMPT")
    print("----------------")
    print(prompt)


if __name__ == "__main__":
    few_shot_prompt()
