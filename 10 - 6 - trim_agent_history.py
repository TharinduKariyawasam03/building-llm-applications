from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain.agents.middleware import before_model
from langchain.chat_models import init_chat_model
from langchain.messages import RemoveMessage
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph.message import REMOVE_ALL_MESSAGES


# Middleware to keep only the latest four messages
@before_model
def keep_last_four(state, runtime):

    messages = state["messages"]

    if len(messages) <= 4:
        return None

    return {
        "messages": [
            RemoveMessage(id=REMOVE_ALL_MESSAGES),
            *messages[-4:]
        ]
    }


# Initialize the model
model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0
)

# Create agent with middleware and checkpointer
agent = create_agent(
    model,
    tools=[],
    middleware=[keep_last_four],
    checkpointer=InMemorySaver()
)

config = {
    "configurable": {
        "thread_id": "t1"
    }
}

# Test the conversation
for text in [
    "My name is Tharindu.",
    "I live in Galle.",
    "I like chess.",
    "I have a dog called Bruno.",
    "What is my name?"
]:

    result = agent.invoke(
        {"messages": [{"role": "user", "content": text}]},
        config
    )

    print(
        len(result["messages"]),
        "messages |",
        result["messages"][-1].text[:60].replace("\n", " ")
    )