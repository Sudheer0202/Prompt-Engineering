def sentiment_analysis_prompt():
    prompt = '''
    Analyze the sentiment of this product review:

    Review:
    The laptop performance is excellent,
    but the battery life is disappointing.

    Identify:
    1. Overall sentiment.
    2. Positive points.
    3. Negative points.
    4. Final sentiment classification.
    '''
    print("\nSENTIMENT ANALYSIS PROMPT")
    print("-------------------------")
    print(prompt)


if __name__ == "__main__":
    sentiment_analysis_prompt()
