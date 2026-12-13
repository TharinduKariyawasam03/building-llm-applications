
# Import load_dotenv to load the API key
from dotenv import load_dotenv
load_dotenv()

# Import LangChain model initialization
from langchain.chat_models import init_chat_model

# Initialize the Groq model
model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0
)

# Start the chat loop
while True:

    # Get a question from the user
    question = input("You: ")

    # Stop the program when the user types quit or exit
    if question in ("quit", "exit"):
        print("Bot: Goodbye!")
        break

    # Send the question to the LLM
    reply = model.invoke(question)

    # Display the AI response
    print("Bot:", reply.text)
