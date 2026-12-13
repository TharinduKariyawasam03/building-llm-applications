
import time

from langchain_core.runnables import RunnableLambda

# A function that takes one second to complete
def slow_square(x):
    time.sleep(1)
    return x * x

# Convert the function into a LangChain Runnable
step = RunnableLambda(slow_square)

# Run three tasks one by one
start = time.time()

print([step.invoke(n) for n in [1, 2, 3]],
      round(time.time() - start), "s one by one")

# Run three tasks using batch
start = time.time()

print(step.batch([1, 2, 3]),
      round(time.time() - start), "s with batch")

# Run with a concurrency limit of 2
start = time.time()

print(
    step.batch(
        [1, 2, 3],
        config={"max_concurrency": 2}
    ),
    round(time.time() - start),
    "s with max_concurrency=2"
)
