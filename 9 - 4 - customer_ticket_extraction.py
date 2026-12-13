
from dotenv import load_dotenv
load_dotenv()

from typing import Literal
from pydantic import BaseModel, Field
from langchain.chat_models import init_chat_model


# Define the Ticket schema
class Ticket(BaseModel):
    customer: str = Field(description="Full name of the customer")
    order_id: str = Field(description="The order number")
    product: str
    category: Literal["defective", "late", "wrong_item", "other"]
    refund_requested: bool
    amount: float = Field(description="Amount paid")


# Customer email
email = """
Hello, my name is Tharindu Kariyawasam.
I ordered a laptop, but I received the wrong item.
My order number is 56789.
I paid 1200.00 and would like a refund.
"""


# Initialize the LLM
model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0
)

# Extract structured information
ticket = model.with_structured_output(Ticket).invoke(email)

# Display the extracted information
print(repr(ticket))

# Perform a calculation using the extracted amount
print(ticket.amount * 2)
