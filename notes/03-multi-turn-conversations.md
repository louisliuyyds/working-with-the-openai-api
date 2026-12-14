# Chapter 3 · Message roles and multi-turn conversations

Page references refer to the original Chapter 3 slides. [DataCamp course](https://www.datacamp.com/courses/working-with-the-openai-api)

## Use message roles (pp. 2–11)

| Role | Purpose in the course and project |
| --- | --- |
| `system` | Sets the assistant's role, tone, scope, and output format for the conversation |
| `user` | Carries the current question, instruction, or source material |
| `assistant` | Holds a model reply or a worked example supplied by the application |

A system message can define what the assistant should handle. Application code still owns permission checks and input and output validation. The Paris exercise starts with `system` as specified in the assignment. Chat Completions also defines the `developer` role for application instructions. [Chat Completions API reference](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create)

## Demonstrate the expected answer with example messages (pp. 13–18)

Start with the system instruction, then add worked pairs of `user` and `assistant` messages. End with the new user input. This example uses two worked pairs to show the preferred length and style.

```python
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(".env")
messages = [
    {"role": "system", "content": "Teach Python using brief definitions and one example."},
    {"role": "user", "content": "What is a list?"},
    {"role": "assistant", "content": "A list is an ordered, mutable sequence, such as [1, 2]."},
    {"role": "user", "content": "What is a tuple?"},
    {"role": "assistant", "content": "A tuple is an ordered, immutable sequence, such as (1, 2)."},
    {"role": "user", "content": "What is a set?"},
]

with OpenAI() as client:
    response = client.chat.completions.create(
        model="gpt-6-luna",
        reasoning_effort="none",
        messages=messages,
        temperature=0.0,
        max_completion_tokens=100,
    )

print(response.choices[0].message.content)
```

## Build and reuse conversation history (pp. 20–28)

1. Start `conversation` with a `system` message that applies to all turns.
2. Append the current question as a `user` message and send the full list as `messages`.
3. Extract the reply and append it as an `assistant` message.
4. Repeat for the next turn. The question below can refer to “those” because the second request includes the first answer.

```python
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(".env")
conversation = [
    {"role": "system", "content": "You are a concise, practical Paris travel guide."},
]
questions = [
    "Name two works a visitor might look for at the Louvre.",
    "Which of those would you suggest for a visitor who prefers sculpture?",
]

with OpenAI() as client:
    for question in questions:
        conversation.append({"role": "user", "content": question})
        response = client.chat.completions.create(
            model="gpt-6-luna",
            reasoning_effort="none",
            messages=conversation,
            temperature=0.0,
            max_completion_tokens=100,
        )
        answer = response.choices[0].message.content
        if not answer or not answer.strip():
            raise RuntimeError("The assistant returned no text.")
        conversation.append({"role": "assistant", "content": answer})
        print(f"Q: {question}\nA: {answer}")
```

The example sends two messages on the first request and four on the second, then holds five messages including the final reply. The repository's default project extends the pattern to three questions, with request sizes of two, four, and six messages. Conversation history increases input token usage over time. For longer sessions, retain the messages relevant to the current turn or summarize older exchanges. [Paris travel guide implementation](../paris_guide.py)
