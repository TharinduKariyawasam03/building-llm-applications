from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain.messages import (
    AIMessage,
    HumanMessage,
    SystemMessage,
    trim_messages,
)

model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0
)

# Original conversation
history = [
    SystemMessage("You are a concise assistant."),
    HumanMessage("My name is Tharindu and I live in Galle."),
    AIMessage("Nice to meet you, Tharindu."),
    HumanMessage("I like chess."),
    AIMessage("Chess is a great game."),
    HumanMessage("I have a dog called Bruno."),
    AIMessage("Bruno is a lovely name."),
    HumanMessage("What is my name?"),
]

# Keep only recent messages
kept = trim_messages(
    history,
    max_tokens=4,
    strategy="last",
    token_counter=len,
    include_system=True,
    start_on="human",
)

# Select older messages to summarise
older = history[1:5]

summary = model.invoke([
    SystemMessage("Summarise the conversation in one sentence."),
    *older
]).text

# Combine the summary with recent messages
compact = [
    history[0],
    HumanMessage(
        f"Here is a summary of the conversation to date: {summary}"
    ),
    *history[5:]
]

# Compare all three approaches
print("Summary   :", summary)
print("Full      :", model.invoke(history).text)
print("Trimmed   :", model.invoke(kept).text)
print("Summarised:", model.invoke(compact).text)