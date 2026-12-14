# Chapter 1 · OpenAI API basics

Page references refer to the original Chapter 1 slides. [DataCamp course](https://www.datacamp.com/courses/working-with-the-openai-api)

## From a chat interface to an API (pp. 11–28)

- OpenAI builds and provides models. ChatGPT is an interactive product. The OpenAI API lets a program use models inside a product or workflow.
- The program sends a request with a model, input, and optional generation settings. The service processes it and returns a response. An application can use that response to draft a product description, summarize a support conversation, or answer a question.

## Endpoints, authentication, and usage (pp. 30–40)

- An endpoint defines the operation and the expected request and response formats. This course uses Chat Completions through `client.chat.completions.create(...)`.
- DataCamp configures API access for its exercises. When working locally, use a project key. The SDK reads `OPENAI_API_KEY` from the environment, and `load_dotenv(".env")` can load it from a Git-ignored file in the repository root. [Repository setup](../README.md#run-the-project)
- Usage costs depend on the model and the input and output tokens. [OpenAI API pricing](https://openai.com/api/pricing/)

## Make a request and read the reply (pp. 41–62)

The original slides use `gpt-4o-mini`. The examples use its listed replacement, `gpt-6-luna`. [OpenAI model deprecations](https://developers.openai.com/api/docs/deprecations)

```python
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(".env")

with OpenAI() as client:
    response = client.chat.completions.create(
        model="gpt-6-luna",
        reasoning_effort="none",
        messages=[
            {"role": "user", "content": "Explain an API endpoint in one sentence."},
        ],
        max_completion_tokens=100,
    )

print(response.choices[0].message.content)
```

| Field | What to look for |
| --- | --- |
| `model` | Which model handles the request |
| `messages` | Ordered message dictionaries with `role` and `content` |
| `response.choices[0].message.content` | Text from the first completion choice |
| `response.choices[0].finish_reason` | Why generation ended. `length` means a token limit was reached |
| `response.usage` | Input, output, and total tokens when usage is available |

Add these lines after the previous example to inspect the same response without sending a second request.

```python
choice = response.choices[0]
print(f"Finish reason: {choice.finish_reason}")

if response.usage is not None:
    usage = response.usage
    print(f"Input tokens: {usage.prompt_tokens}")
    print(f"Output tokens: {usage.completion_tokens}")
    print(f"Total tokens: {usage.total_tokens}")
```

See the API reference for the request parameters and full response schema. [Chat Completions API reference](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create)
