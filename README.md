# Working with the OpenAI API

Study notes and a Python CLI for DataCamp's Paris travel guide project. The guide uses OpenAI Chat Completions to answer three questions about Paris or a custom list. It sends earlier turns with each request so follow-up questions can refer to previous answers.

## Run the project

Use Python 3.10 or later and an OpenAI project with API access. Each question sends a separate Chat Completions request, billed to the project that owns the API key. [OpenAI quickstart](https://developers.openai.com/api/docs/quickstart)

```bash
git clone https://github.com/louisliuyyds/working-with-the-openai-api.git
cd working-with-the-openai-api
```

Create a virtual environment, install the requirements, and copy the credential template.

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

**macOS / Linux**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
cp .env.example .env
```

Create a project key and paste it into `OPENAI_API_KEY=` in your local `.env`. You can also set `OPENAI_API_KEY` in your shell. If both are set, the environment variable takes precedence. Git ignores the local `.env` file. [OpenAI API keys](https://platform.openai.com/api-keys)

Run the guide with its three default questions or supply your own as quoted arguments.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe paris_guide.py
.\.venv\Scripts\python.exe paris_guide.py "What is the Musée d’Orsay known for?" "What artwork should I see there first?"
```

**macOS / Linux**

```bash
.venv/bin/python paris_guide.py
.venv/bin/python paris_guide.py "What is the Musée d’Orsay known for?" "What artwork should I see there first?"
```

The CLI prints each question and answer in order. The default questions cover driving distance from the Eiffel Tower to the Louvre, the location of the Arc de Triomphe, and artworks to see at the Louvre. Driving distances vary by route, and gallery displays can change.

## How the guide works

- `build_conversation()` returns a list of dictionaries with `role` and `content` keys. It starts with a `system` message and appends one `user` and one `assistant` message per turn. The default conversation has seven messages.
- Each request uses `temperature=0.0` and `max_completion_tokens=100`. The project defaults to `gpt-6-luna` with `reasoning_effort="none"` to enable custom temperature. The course's original `gpt-4o-mini` model is scheduled to shut down on January 14, 2027. [Model deprecations](https://developers.openai.com/api/docs/deprecations) · [GPT-6 parameter compatibility](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6-astra)
- The CLI reads text from the `"content"` key and reports a clear error for a missing key, a failed request, or an empty reply.

To use the conversation builder in another script, set `OPENAI_API_KEY` in the environment and pass an SDK client to the function. The CLI loads `.env` when you run it directly.

```python
from openai import OpenAI
from paris_guide import build_conversation

with OpenAI() as client:
    conversation = build_conversation(client, ["Where is the Arc de Triomphe?"])
```

## Run tests offline

Use the virtual environment's Python to run `python -m unittest discover -s tests -v`. The test uses a mock HTTP transport to verify the three requests, their parameters, and the CLI output without an API key.

## Course notes

The notes reference the original slide page numbers. Run the Python examples from the repository root with the virtual environment configured above. The cost calculation in Chapter 2 also runs offline.

| Chapter | Topics and examples |
| --- | --- |
| [1. OpenAI API basics](notes/01-openai-api-basics.md) | Authentication, a first Chat Completions request, and response metadata |
| [2. Text tasks and prompting](notes/02-text-and-prompting.md) | Summarization, rewriting, token costs, temperature, and zero-, one-, and few-shot prompting |
| [3. Multi-turn conversations](notes/03-multi-turn-conversations.md) | Message roles, example messages, and a conversation history with a follow-up question |

The notes and project are based on DataCamp's [Working with the OpenAI API](https://app.datacamp.com/learn/courses/working-with-the-openai-api) and [Planning a Trip to Paris with the OpenAI API](https://app.datacamp.com/learn/projects/1849). The course slides remain the property of their respective rights holders. The original code in this repository uses the [MIT License](LICENSE).
