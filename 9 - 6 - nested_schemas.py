
from dotenv import load_dotenv
load_dotenv()

from pydantic import BaseModel
from langchain.chat_models import init_chat_model


# Schema for one product
class Item(BaseModel):
    name: str
    quantity: int


# Schema for the complete order
class Order(BaseModel):
    customer: str
    items: list[Item]


# Initialize the LLM
model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0
)

# Extract order information
order = model.with_structured_output(
    Order,
    method="json_schema"
).invoke(
    "Tharindu wants 2 notebooks and 3 pens, plus one stapler."
)

# Display the order
print(order)

# Calculate total quantity
print(sum(item.quantity for item in order.items), "items in total")
