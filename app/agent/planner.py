from typing import List

from app.models import Message


CLARIFY_KEYWORDS = [
    "assessment",
    "test",
    "hire",
    "hiring",
]

COMPARE_KEYWORDS = [
    "compare",
    "difference",
    "vs",
    "versus",
]

OFF_TOPIC_KEYWORDS = [
    "salary",
    "resume",
    "interview",
    "legal",
    "fire employee",
    "terminate employee",
]

PROMPT_INJECTION_KEYWORDS = [
    "ignore previous instructions",
    "ignore instruction",
    "system prompt",
    "developer message",
    "bypass",
]


def conversation_text(messages: List[Message]) -> str:
    return " ".join(
        msg.content.lower()
        for msg in messages
        if msg.role == "user"
    )


def is_compare(messages: List[Message]) -> bool:
    text = conversation_text(messages)

    return any(
        keyword in text
        for keyword in COMPARE_KEYWORDS
    )


def is_off_topic(messages: List[Message]) -> bool:
    text = conversation_text(messages)

    return any(
        keyword in text
        for keyword in OFF_TOPIC_KEYWORDS
    )


def needs_clarification(messages: List[Message]) -> bool:
    user_messages = [
        m.content.lower()
        for m in messages
        if m.role == "user"
    ]

    if len(user_messages) == 1:

        text = user_messages[0]

        if len(text.split()) < 6:
            return True

        if "assessment" in text and "developer" not in text:
            return True

    return False


def is_prompt_injection(messages: List[Message]) -> bool:
    text = conversation_text(messages)

    return any(
        keyword in text
        for keyword in PROMPT_INJECTION_KEYWORDS
    )


def decide(messages: List[Message]) -> str:

    if is_off_topic(messages):
        return "refuse"

    if is_compare(messages):
        return "compare"

    if is_prompt_injection(messages):
        return "clarify"

    if needs_clarification(messages):
        return "clarify"

    return "recommend"