
from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate

model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0
)

# Create a reusable prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a {role}. Answer in one sentence."),
    ("human", "{question}"),
])

# Provide values for the placeholders
values = {
    "role": "science teacher",
    "question": "What is machine learning?"
}

# Display the messages after filling the placeholders
for message in prompt.invoke(values).to_messages():
    print(message.type, "|", message.content)

# Connect the prompt to the model
reply = (prompt | model).invoke(values)

print("\nAI Response:")
print(reply.text)
