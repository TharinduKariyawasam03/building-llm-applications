
from dotenv import load_dotenv
load_dotenv()

from typing_extensions import Annotated, TypedDict
from langchain.chat_models import init_chat_model


# Define the Movie dictionary schema
class MovieDict(TypedDict):
    title: Annotated[str, ..., "The title of the movie"]
    year: Annotated[int, ..., "The year of the movie"]


# Initialize the LLM
model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0
)

# Get structured output
result = model.with_structured_output(
    MovieDict,
    method="json_schema"
).invoke("Provide details about the movie Inception")

# Display the result
print(type(result).__name__, result)
