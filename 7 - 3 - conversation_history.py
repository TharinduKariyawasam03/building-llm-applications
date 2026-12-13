
from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain.messages import AIMessage, HumanMessage

model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0
)

messages = [
    HumanMessage("Hi, my name is Tharindu."),
    
    AIMessage("Nice to meet you, Tharindu. How can I help?"),
    
    HumanMessage("What did I tell you about my name"),
]


reply = model.invoke(messages)

print(reply.text)
