
from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model

# Initialize the LLM
model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0
)

# First request
print(model.invoke("My name is Tharindu.").text)

# Second request
print(model.invoke("What is my name?").text)
