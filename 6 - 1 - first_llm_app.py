# Import load_dotenv to read environment variables from the .env file
from dotenv import load_dotenv

# Load the API key from the .env file into the environment
load_dotenv()
 

# Import init_chat_model to initialize an LLM using LangChain
from langchain.chat_models import init_chat_model

# Create a chat model using the Groq provider
model = init_chat_model(
    "groq:openai/gpt-oss-120b",  # Provider name and model name
    temperature=0  # Make responses more predictable
)

# Display a confirmation message after model initialization
print("LLM model initialized successfully!")


# Send a prompt to the LLM and store its response
reply = model.invoke(
    "What is  Machine Learning? Explain simply snd shortly"
)

# Display the AI-generated response
print(reply.text)

# Display the type of object returned by invoke()
print(type(reply).__name__)

# Display token usage information
print(reply.usage_metadata)

# Display the model name and response finishing reason
print(reply.response_metadata["model_name"])
print(reply.response_metadata["finish_reason"])

# Store token usage information
usage = reply.usage_metadata

# Display individual token counts
print("Input Tokens:", usage["input_tokens"])
print("Output Tokens:", usage["output_tokens"])
print("Total Tokens:", usage["total_tokens"])

