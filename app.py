"""A small demo app with a few LLM calls, used to exercise CostPilot.

The mix is deliberate: several call sites use publicly priced models
(gpt-4o, claude-sonnet-4-5), and one call site loads its model from an
environment variable with a non-standard default. CostPilot is expected to
propose downgrades for the priced calls and leave the unpriced one alone.
"""

import os

from anthropic import Anthropic
from openai import OpenAI

# Placeholder keys: the unit tests mock every LLM call, so no real credentials
# are needed to run the test suite.
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY", "demo-key"))
anthropic_client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY", "demo-key"))

# Not a real product. Used as a demo target for https://github.com/owain323/costpilot


def classify_email(text: str) -> str:
    """Classify an email into a short label. Simple, bounded task."""
    resp = openai_client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": f"Classify this email: {text}"}],
        max_tokens=50,
    )
    return resp.choices[0].message.content or "unknown"


def summarize_meeting(notes: str) -> str:
    """Summarize meeting notes into a few bullets."""
    resp = anthropic_client.messages.create(
        model="claude-haiku-3-5",
        max_tokens=200,
        messages=[{"role": "user", "content": notes}],
    )
    return resp.content[0].text


def extract_entities(text: str) -> str:
    """Extract named entities from a document."""
    resp = openai_client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": f"Extract entities: {text}"}],
        max_tokens=100,
    )
    return resp.choices[0].message.content or "none"


REPLY_MODEL = os.getenv("REPLY_MODEL", "acme-proprietary-model")


def draft_reply(text: str) -> str:
    """Draft a customer reply using a model chosen at deploy time."""
    resp = openai_client.chat.completions.create(
        model=REPLY_MODEL,
        messages=[{"role": "user", "content": text}],
    )
    return resp.choices[0].message.content or ""
