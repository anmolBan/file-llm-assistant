from llm_assistant import run_llm_assistant

def main():

    print("File Assistant (LLM + Tools)")
    print("---------------------------")

    while True:

        query = input("\nAsk something: ")

        if query.lower() == "exit":
            break

        result = run_llm_assistant(query)

        print("\nResult:")
        print(result)


if __name__ == "__main__":
    main()