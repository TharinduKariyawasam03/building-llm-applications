# Building LLM Applications

<p align="center">
  <strong>Exploring Large Language Models, Generative AI, and Practical AI Application Development</strong>
</p>

A hands-on Python learning repository focused on building applications powered by Large Language Models (LLMs) using **LangChain, Groq, and modern AI development tools**.

This repository documents my practical journey from understanding LLM fundamentals to developing real-world LLM applications through coding exercises, experiments, and projects.

## 🎯 Project Goals

- Understand how Large Language Models work.
- Build practical applications using LangChain.
- Learn prompt engineering and message management.
- Implement streaming and batch processing.
- Generate reliable structured outputs.
- Develop conversational AI applications with memory.
- Explore modern LLM application development patterns.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| LangChain | LLM application development |
| Groq | LLM inference provider |
| GPT-OSS 120B | Language model used in experiments |
| Pydantic | Data validation and structured output |
| LangGraph | Agent and workflow development |
| uv | Python package and environment management |
| Git & GitHub | Version control |

## 📚 Learning Roadmap

### Part 1 – Generative AI Foundations

- Introduction to Generative AI
- Generative AI vs AI Agents vs Agentic AI
- How Large Language Models are built
- Pretraining, instruction tuning, and preference tuning

### Part 2 – Building with LLMs

| Lesson | Topic | Status |
|---|---|---|
| 5 | LangChain Essentials | Completed |
| 6 | Your First LLM App | Completed |
| 7 | Messages and Prompts | Completed |
| 8 | Streaming and Batch | Completed |
| 9 | Structured Output | Completed |
| 10 | A Chatbot with Memory | Completed |

### Upcoming Topics

- Retrieval-Augmented Generation (RAG)
- Document Loading and Chunking
- Embeddings and Vector Stores
- RAG Pipelines
- AI Agents and Tool Calling
- Multi-Agent Systems
- Agentic Workflows
- Fine-Tuning and Quantization
- Production LLM Applications

## 📂 Repository Structure

```text
building-llm-applications/
│
├── 6 - 1 - first_llm_app.py
├── 6 - 2 - provider_test.py
├── 6 - 3 - interactive_chat.py
├── 6 - 4 - text_summarizer.py
├── 6 - 5 - temperature_test.py
│
├── 7 - 1 - message_details.py
├── 7 - 2 - message_list.py
├── 7 - 3 - conversation_history.py
├── 7 - 4 - tool_message.py
├── 7 - 5 - prompt_template.py
│
├── 8 - 1 - streaming_demo.py
├── 8 - 2 - stream_vs_invoke.py
├── 8 - 3 - reasoning_effort_test.py
├── 8 - 4 - stream_full_reply.py
├── 8 - 5 - batch_demo.py
├── 8 - 6 - llm_batch_demo.py
│
├── 9 - 1 - schema_definition.py
├── 9 - 2 - structured_movie_output.py
├── 9 - 3 - pydantic_validation.py
├── 9 - 4 - customer_ticket_extraction.py
├── 9 - 5 - optional_fields.py
├── 9 - 6 - nested_schemas.py
├── 9 - 7 - pydantic_vs_typeddict.py
│
├── 10 - 1 - no_memory.py
├── 10 - 2 - conversation_history.py
├── 10 - 3 - trim_history.py
├── 10 - 4 - trim_and_summarise.py
├── 10 - 5 - checkpointer_memory.py
├── 10 - 6 - trim_agent_history.py
│
├── .gitignore
├── README.md
├── pyproject.toml
└── uv.lock
```

*The structure above describes the intended lesson-file organization. Update it as new lessons and files are added.*

## ⚙️ Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/TharinduKariyawasam03/building-llm-applications.git
```

### 2. Navigate to the project

```bash
cd building-llm-applications
```

### 3. Install dependencies

```bash
uv sync
```

### 4. Configure your API key

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

Keep your API key private. Never commit `.env` to GitHub.

### 5. Run an application

```bash
uv run python "6 - 1 - first_llm_app.py"
```

## 🔐 Security

Sensitive files and generated environment files are excluded using `.gitignore`.

- `.env`
- `.venv/`
- `__pycache__/`
- `*.pyc`

## 👨‍💻 About Me

I'm a Data Science undergraduate at the Sri Lanka Institute of Information Technology (SLIIT), interested in Machine Learning, Generative AI, Large Language Models, and Agentic AI.

My goal is to develop practical AI engineering skills by building and experimenting with real-world applications.

## 🔗 Connect With Me

- GitHub: [Tharindu Kariyawasam](https://github.com/TharinduKariyawasam03)

---

⭐ This repository is continuously evolving as I explore and build applications with Large Language Models.