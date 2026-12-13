from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import InMemorySaver

# Initialize the model
model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0
)

# Create an agent with a checkpointer
agent = create_agent(
    model,
    tools=[],
    system_prompt="You are a concise assistant.",
    checkpointer=InMemorySaver()  # This enables the agent to save conversation state in memory.
)

# Function to send a message to a specific conversation
def say(text, thread):

    config = {
        "configurable": {
            "thread_id": thread  # This tells the checkpointer which conversation to retrieve and update.
        }
    }

    result = agent.invoke(
        {"messages": [{"role": "user", "content": text}]},
        config
    )

    return len(result["messages"]), result["messages"][-1].text


# Test two separate conversations
print("priya:", say(
    "My name is Priya and I live in Pune.",
    "priya"
))

print("priya:", say(
    "What is my name?",
    "priya"
))

print("sam  :", say(
    "What is my name?",
    "sam"
))

print("priya:", say(
    "Where do I live?",
    "priya"
))