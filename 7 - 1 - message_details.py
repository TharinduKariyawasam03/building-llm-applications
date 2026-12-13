# Import load_dotenv to read environment variables from the .env file
from dotenv import load_dotenv

# Load the API key from the .env file into the environment
load_dotenv()

from langchain.messages import HumanMessage

# Create a HumanMessage object
message = HumanMessage(
    content="Explain Machine Learning.",
    name="Tharindu",
    id="message_001"
)

# Display message type, name and ID
print(message.type, message.name, message.id)

# Display message content
print(message.content)