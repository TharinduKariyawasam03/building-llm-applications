# Import load_dotenv to load environment variables
from dotenv import load_dotenv

# Load the API key from the .env file
load_dotenv()

# Import the Groq chat model class
from langchain_groq import ChatGroq

# Initialize the Groq model directly
model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

# Send a prompt to the model
reply = model.invoke(
    "What is  Machine Learning? Explain simply snd shortly"
)

# Display the AI response
print(reply.text)
