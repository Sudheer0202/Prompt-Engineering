from zero_shot import zero_shot_prompt
from few_shot import few_shot_prompt
from role_based import role_based_prompt
from chain_of_thought import chain_of_thought_prompt
from summarization import summarization_prompt
from sentiment_analysis import sentiment_analysis_prompt
from structured_output import structured_output_prompt
from prompt_comparison import prompt_comparison


def main():
    while True:
        print("\n================================")
        print("       PROMPT ENGINEERING")
        print("================================")
        print("1. Zero-Shot Prompting")
        print("2. Few-Shot Prompting")
        print("3. Role-Based Prompting")
        print("4. Chain-of-Thought Prompting")
        print("5. Summarization")
        print("6. Sentiment Analysis")
        print("7. Structured Output")
        print("8. Prompt Comparison")
        print("9. Exit")

        choice = input("\nEnter your choice (1-9): ")

        if choice == "1":
            zero_shot_prompt()
        elif choice == "2":
            few_shot_prompt()
        elif choice == "3":
            role_based_prompt()
        elif choice == "4":
            chain_of_thought_prompt()
        elif choice == "5":
            summarization_prompt()
        elif choice == "6":
            sentiment_analysis_prompt()
        elif choice == "7":
            structured_output_prompt()
        elif choice == "8":
            prompt_comparison()
        elif choice == "9":
            print("Thank you for using Prompt Engineering!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
