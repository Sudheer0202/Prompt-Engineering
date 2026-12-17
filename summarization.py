def summarization_prompt():
    prompt = '''
    Summarize the following paragraph in exactly 3 bullet points.
    Use simple English.

    Artificial Intelligence is a technology that enables machines
    to perform tasks that normally require human intelligence.
    It is used in healthcare, education, banking, transportation,
    and many other industries. AI helps improve efficiency,
    automate tasks, and support decision-making.
    '''
    print("\nSUMMARIZATION PROMPT")
    print("--------------------")
    print(prompt)


if __name__ == "__main__":
    summarization_prompt()
