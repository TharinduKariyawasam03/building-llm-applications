# Import and load environment variables
from dotenv import load_dotenv
load_dotenv()

# Initialize the LLM
from langchain.chat_models import init_chat_model

model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0
)

# Example customer feedback
feedback = """
The delivery was late, but the product quality was excellent.
The customer service team was helpful.
"""

# Ask the LLM to summarize the feedback
reply = model.invoke(
    f"Summarize this customer feedback in one sentence: {feedback}"
)

# Display the summary
print("Summary:", reply.text)