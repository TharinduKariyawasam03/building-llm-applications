
from dotenv import load_dotenv
load_dotenv()

import time

from langchain.chat_models import init_chat_model

for effort in ["low", "medium"]:

    model = init_chat_model(
        "groq:openai/gpt-oss-120b",
        temperature=0,
        reasoning_effort=effort
    )

    start, first, chunks, with_text = time.time(), None, 0, 0

    for chunk in model.stream(
        "Write a 120 word paragraph about parrots."
    ):
        chunks += 1

        if chunk.text:
            with_text += 1
            first = first or time.time() - start

    print(
        f"{effort:>6}: {chunks} chunks, "
        f"{with_text} with text, "
        f"first text after {first:.2f}s"
    )
