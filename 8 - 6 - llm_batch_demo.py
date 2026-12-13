
from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model

# Initialize the LLM
model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0,
    reasoning_effort="low"
)

# Create a list of questions
questions = [
    "Why do parrots have colorful feathers? One sentence.",
    "How do airplanes fly? One sentence.",
    "What is quantum computing? One sentence.",
]

# Send all questions using batch()
replies = model.batch(questions)

# Display each question with its corresponding answer
for question, reply in zip(questions, replies):
    print(question)
    print("  ->", reply.text)
