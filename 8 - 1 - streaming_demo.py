
from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model

model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0,
    reasoning_effort="low"
)

for chunk in model.stream(
    "Write a 100 word paragraph about parrots."
):
    if chunk.text:
            print(chunk.text, end="", flush=True)
