from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage, SystemMessage

model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0
)

# Store the conversation
history = [
    SystemMessage("You are a concise assistant.")
]

# Function to handle each user message
def chat(text):

    # Add user's message
    history.append(HumanMessage(text))

    # Send complete history to the model
    reply = model.invoke(history)

    # Save model's reply
    history.append(reply)

    return reply


# Test the conversation
for text in [
    "My name is Tharindu and I live in Galle.",
    "I like chess.",
    "What is my name?"
]:
    reply = chat(text)

    print(
        f"{len(history):>2} messages | "
        f"{reply.usage_metadata['input_tokens']:>3} input tokens | "
        f"{reply.text}"
    )