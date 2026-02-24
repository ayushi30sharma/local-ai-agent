from agent import create_my_agent

def main():
    agent = create_my_agent()

    print("=== AI Agent ===")
    print("Type 'exit' to quit\n")

    while True:
        query = input("You: ")

        if query.lower() == "exit":
            print("Goodbye 👋")
            break

        try:
            result = agent.invoke(
                {"messages": [{"role": "user", "content": query}]}
            )

            # Safely extract last message
            ai_message = result["messages"][-1]
            print("AI:", ai_message.content)

        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    main()