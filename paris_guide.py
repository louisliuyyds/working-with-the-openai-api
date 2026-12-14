"""Answer the DataCamp Paris travel questions with OpenAI Chat Completions."""

import argparse
import os
import sys
from collections.abc import Sequence
from pathlib import Path

from dotenv import load_dotenv
from openai import APIConnectionError, APIStatusError, OpenAI
from openai.types.chat import ChatCompletionMessageParam


DEFAULT_MODEL = "gpt-6-luna"
DEFAULT_QUESTIONS = (
    "How far away is the Louvre from the Eiffel Tower (in miles) if you are driving?",
    "Where is the Arc de Triomphe?",
    "What are the must-see artworks at the Louvre Museum?",
)
SYSTEM_MESSAGE = (
    "You are a Paris travel guide for Peterman Reality Tours. "
    "Answer in the language of the question using concise, practical details. "
    "Give driving distances as estimates in the requested units and note that "
    "the route affects the distance. Acknowledge uncertainty about current "
    "conditions, opening hours, or artwork availability."
)


class MissingAnswerError(RuntimeError):
    """Raised when a completion contains no usable text."""


def build_conversation(
    client: OpenAI,
    questions: Sequence[str] = DEFAULT_QUESTIONS,
    *,
    model: str = DEFAULT_MODEL,
) -> list[ChatCompletionMessageParam]:
    """Return one system message followed by an alternating question and answer history."""
    conversation: list[ChatCompletionMessageParam] = [
        {"role": "system", "content": SYSTEM_MESSAGE}
    ]

    for turn, question in enumerate(questions, start=1):
        conversation.append({"role": "user", "content": question})
        response = client.chat.completions.create(
            model=model,
            messages=conversation,
            reasoning_effort="none",
            temperature=0.0,
            max_completion_tokens=100,
        )
        answer = response.choices[0].message.content if response.choices else None
        if not answer or not answer.strip():
            raise MissingAnswerError(f"No text answer was returned for question {turn}.")
        conversation.append({"role": "assistant", "content": answer.strip()})

    return conversation


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "questions", nargs="*", help="questions in order (defaults to the three course questions)"
    )
    args = parser.parse_args(argv)
    if any(not question.strip() for question in args.questions):
        parser.error("questions must contain text")

    load_dotenv(Path(__file__).with_name(".env"))
    if not os.getenv("OPENAI_API_KEY", "").strip():
        print("Set OPENAI_API_KEY in the environment or in .env.", file=sys.stderr)
        return 2

    try:
        with OpenAI() as client:
            conversation = build_conversation(client, args.questions or DEFAULT_QUESTIONS)
    except APIConnectionError:
        print("Could not reach the OpenAI API. Check the connection and try again.", file=sys.stderr)
        return 1
    except APIStatusError as error:
        hints = {
            401: "Check OPENAI_API_KEY.",
            403: "Check the project's model permissions.",
            404: "Check that the model is available to this project.",
            429: "Check the project's rate limits and API quota.",
        }
        hint = hints.get(error.status_code, "Check the API status and try again.")
        print(f"OpenAI API returned HTTP {error.status_code}. {hint}", file=sys.stderr)
        return 1
    except MissingAnswerError as error:
        print(str(error), file=sys.stderr)
        return 1

    for message in conversation[1:]:
        label = "Q" if message["role"] == "user" else "A"
        print(f"{label}: {message['content']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
