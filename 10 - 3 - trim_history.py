from dotenv import load_dotenv
load_dotenv()

from langchain.messages import (
    HumanMessage,
    AIMessage,
    SystemMessage,
    trim_messages,
)

# Create a conversation history
history = [
    SystemMessage("You are a concise assistant."),
    HumanMessage("My name is Tharindu."),
    AIMessage("Nice to meet you, Tharindu."),
    HumanMessage("I live in Galle."),
    AIMessage("Galle is a lovely city."),
    HumanMessage("I like chess."),
    AIMessage("Chess is a great game."),
]

# Trim the conversation history
kept = trim_messages(
    history,
    max_tokens=6,
    strategy="last",
    token_counter=len,
    include_system=True,
    start_on="human",
)

# Display original and trimmed histories
print("Original messages:", len(history))
print("Kept messages:", len(kept))

print("\nKept conversation:")
for message in kept:
    print(message.type, ":", message.content)