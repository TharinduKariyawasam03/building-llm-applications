
from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain.messages import AIMessage, HumanMessage, ToolMessage

model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0
)

messages = [
    HumanMessage("What is the weather in Galle?"),

    AIMessage(
        content="",
        tool_calls=[
            {
                "name": "get_weather",
                "args": {"location": "Galle"},
                "id": "call_123"
            }
        ]
    ),

    ToolMessage(
        content="Sunny, 30 C",
        tool_call_id="call_123"
    ),
]

reply = model.invoke(messages)

print(reply.text)
