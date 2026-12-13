
from dotenv import load_dotenv
load_dotenv()

import time

from langchain.chat_models import init_chat_model

model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0,
    reasoning_effort="low"
)

question = "Write a 250 word paragraph about parrots."

# Measure streaming
start = time.time()
first = None

for chunk in model.stream(question):
    if chunk.text and first is None:
        first = time.time() - start

print(
    f"stream: first text after {first:.2f}s, "
    f"finished after {time.time() - start:.2f}s"
)

# Measure invoke
start = time.time()

reply = model.invoke(question)

print(
    f"invoke: {len(reply.text.split())} words, "
    f"all there after {time.time() - start:.2f}s"
)
