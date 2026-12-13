
from dotenv import load_dotenv
load_dotenv()

from typing import Literal, Optional
from pydantic import BaseModel, Field
from langchain.chat_models import init_chat_model


# Original schema: all fields are required
class Ticket(BaseModel):
    customer: str
    order_id: str
    product: str
    category: Literal["defective", "late", "wrong_item", "other"]
    refund_requested: bool
    amount: float


# New schema: some fields can be missing
class TicketOptional(BaseModel):
    customer: str
    order_id: Optional[str] = Field(
        None,
        description="The order number, or null if the message has none"
    )
    product: str
    category: Literal["defective", "late", "wrong_item", "other"]
    refund_requested: bool
    amount: Optional[float] = Field(
        None,
        description="Amount paid, or null if not stated"
    )


# Email without order number and amount
email = """
Hello, Tharindu Kariyawasam here.
The headphones I bought stopped working after a week.
I would like my money back.
"""

model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0
)


# Try the original schema
try:
    print(model.with_structured_output(Ticket).invoke(email))
except Exception as error:
    print(type(error).__name__, str(error)[:80])


# Try the optional schema
print(model.with_structured_output(TicketOptional).invoke(email))
