
from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model

# Initialize the model with temperature 1
model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=2
)

# Send the same question three times
for i in range(3):
    reply = model.invoke(
        "Give me a creative name for an AI company. (only one)"
    )

    print(f"Response {i + 1}:")
    print(reply.text)
    print(reply.usage_metadata)
    print("----------------")
