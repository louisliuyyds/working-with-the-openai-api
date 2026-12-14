# Chapter 2 · Text tasks and prompt design

Page references refer to the original Chapter 2 slides. [DataCamp course](https://www.datacamp.com/courses/working-with-the-openai-api)

## Answer, rewrite, and summarize (pp. 2–6)

- For question answering, ask a direct question and add context when the answer depends on it.
- For rewriting, specify the changes and which source details to preserve. For summarization, specify the audience, length, and information to keep.
- Put the task instruction before the source text. For creative writing, specify the audience, tone, facts to include, and deliverable.

This example runs two prompts against the same source. The first extracts the problem and resolution. The second changes the tone and format.

```python
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(".env")
source = (
    "A visitor did not receive their ticket confirmation. "
    "Support found a typo in the email address, fixed it, and resent the ticket."
)

tasks = {
    "Summary": "Summarize the problem and resolution in two short bullets.",
    "Rewrite": "Write a friendly one-sentence update to the visitor using only these facts.",
}

with OpenAI() as client:
    for label, instruction in tasks.items():
        response = client.chat.completions.create(
            model="gpt-6-luna",
            reasoning_effort="none",
            messages=[{"role": "user", "content": f"{instruction}\n\nSource:\n{source}"}],
            temperature=0.0,
            max_completion_tokens=100,
        )
        print(f"{label}: {response.choices[0].message.content}")
```

## Estimate token usage and cost (pp. 7–11)

A token is a unit of text processed by the model. A word can span several tokens. `max_completion_tokens` sets an upper bound on generation, including reasoning tokens for models that emit them. A response that reaches its limit can end with `finish_reason="length"`. [OpenAI Tokenizer](https://platform.openai.com/tokenizer) · [Chat Completions API reference](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create)

The slides estimate a cost from input usage and the output limit. After a call, use `response.usage.prompt_tokens` and `response.usage.completion_tokens` to estimate from actual usage. The offline example below uses sample counts and fictional rates for an uncached text request. Replace the rates with those for your model and apply the relevant cached-input rate when applicable. [OpenAI API pricing](https://openai.com/api/pricing/)

```python
from decimal import Decimal

input_tokens = 850
output_tokens = 125
input_dollars_per_million = Decimal("0.20")
output_dollars_per_million = Decimal("0.80")

cost = (
    input_tokens * input_dollars_per_million
    + output_tokens * output_dollars_per_million
) / 1_000_000

print(f"Estimated cost: ${cost:.6f}")  # Estimated cost: $0.000270
```

## Compare temperatures for text generation (pp. 13–18)

The slides use ad copy and product descriptions to show how a prompt can specify product features, tone, and audience. On models that support it, a lower `temperature` generally gives more consistent answers. A higher value can produce more variety. Even `0.0` can produce different answers across runs. The Paris project uses `0.0` and a 100-token budget per reply. [Chat Completions API reference](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create)

Keep the prompt and token limit fixed so you can compare two sampling settings.

```python
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(".env")
prompt = (
    "Write one tagline of up to eight words for a reusable water bottle. "
    "The audience is city cyclists. Use an upbeat tone."
)

with OpenAI() as client:
    for temperature in (0.0, 0.8):
        response = client.chat.completions.create(
            model="gpt-6-luna",
            reasoning_effort="none",
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
            max_completion_tokens=40,
        )
        print(f"Temperature {temperature}: {response.choices[0].message.content}")
```

## Compare zero-, one-, and few-shot prompting (pp. 20–28)

| Approach | Number of examples | Purpose |
| --- | --- | --- |
| Zero-shot | 0 | Define the task, labels, and expected output |
| One-shot | 1 | Demonstrate one labeled input and the desired format |
| Few-shot | Several | Show how the labels apply to representative and borderline inputs |

The slides demonstrate sentiment and habitat classification. The example below keeps the review, instructions, and generation settings fixed while changing how many labeled examples the prompt contains. Try more reviews outside the example set to see how consistently the model applies the scale.

```python
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(".env")
instruction = (
    "Rate the review's sentiment from 1 (very negative) to 5 (very positive). "
    "Return only the integer."
)
examples = [
    '"Delivery was two days late and the box was damaged." -> 1',
    '"The item was fine, but the packaging could be better." -> 3',
    '"Everything arrived early and works perfectly." -> 5',
]
review = "The bag is well made, though shipping took longer than expected."

with OpenAI() as client:
    for label, example_count in (("Zero-shot", 0), ("One-shot", 1), ("Few-shot", 3)):
        prompt = "\n".join([instruction, *examples[:example_count], f'Review: "{review}"'])
        response = client.chat.completions.create(
            model="gpt-6-luna",
            reasoning_effort="none",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.0,
            max_completion_tokens=10,
        )
        print(f"{label}: {response.choices[0].message.content}")
```
