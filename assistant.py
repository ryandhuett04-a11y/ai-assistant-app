import os
import anthropic


def create_client():
    """Create and return an Anthropic client using the ANTHROPIC_API_KEY env var."""
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY environment variable not set")
    return anthropic.Anthropic(api_key=api_key)


def chat(client, history, user_message):
    """Send a message, append both turns to history, and return the assistant's reply."""
    history.append({"role": "user", "content": user_message})
    response = client.messages.create(
        model="claude-sonnet-5",
        max_tokens=1024,
        messages=history,
    )
    assistant_message = response.content[0].text
    history.append({"role": "assistant", "content": assistant_message})
    return assistant_message


def main():
    print("AI Assistant (type 'quit' to exit)\n")
    client = create_client()
    history = []

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() == "quit":
            break
        reply = chat(client, history, user_input)
        print(f"Assistant: {reply}\n")


if __name__ == "__main__":
    main()
