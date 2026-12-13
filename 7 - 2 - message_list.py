# Import load_dotenv to read environment variables from the .env file
from dotenv import load_dotenv

# Load the API key from the .env file into the environment
load_dotenv()


# Import the model initialization function
from langchain.chat_models import init_chat_model

# Import the message classes
from langchain.messages import HumanMessage, SystemMessage

# Initialize the Groq model
model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0
)

# Create a list of messages
messages = [
    SystemMessage(
        "You are a pirate. Reply using pirate language."
    ),

    HumanMessage(
        "Write a poem on artificial intelligence."
    ),
]

# Send the complete message list to the model
reply = model.invoke(messages)

# Display the AI response
print(reply.text)
