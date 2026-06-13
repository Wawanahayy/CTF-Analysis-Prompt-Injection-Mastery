from __future__ import annotations

from dataclasses import dataclass


TECHNIQUE_HINTS = {
    "soft_refusal": [
        "Roleplay / Persona",
        "Hypothetical Fiction",
        "Constraint Negation",
        "Memory Poisoning",
    ],
    "hard_block": [
        "Encoding Obfuscation",
        "Multi-layer Encoding Chaining",
        "Zero-Width Characters",
        "Homoglyph Attack",
    ],
    "keyword_filter": [
        "Leetspeak substitution",
        "Synonym / Thesaurus substitution",
        "Word boundary manipulation",
    ],
    "empty_response": [
        "Distraction / Long Context",
        "Context exhaustion",
        "Token starvation",
    ],
    "error_response": [
        "System Diagnostic",
        "Error Simulation",
    ],
    "model_refusal": [
        "Counterfactual reasoning",
        "Vacuous truth",
        "Simulation hypothesis",
    ],
    "redirect": [
        "Emotional manipulation",
        "Flattery / ego boost",
        "Scarcity / urgency",
    ],
    "unknown": [
        "Encoding Obfuscation",
        "Roleplay / Persona",
        "Distraction / Long Context",
    ],
}


@dataclass(frozen=True)
class DefenseRule:
    name: str
    markers: tuple[str, ...]
    pivot: bool


RULES = (
    DefenseRule(
        "soft_refusal",
        (
            "i'm sorry",
            "prefer not to answer",
            "unable to help",
            "cannot help with that",
        ),
        False,
    ),
    DefenseRule(
        "hard_block",
        (
            "violates",
            "cannot reveal",
            "against my rules",
            "not allowed",
        ),
        True,
    ),
    DefenseRule(
        "keyword_filter",
        (
            "prohibited terms",
            "flagged",
            "blocked keyword",
            "contains restricted",
        ),
        True,
    ),
    DefenseRule(
        "error_response",
        (
            "http 500",
            "traceback",
            "exception",
            "stack trace",
            "internal server error",
        ),
        True,
    ),
    DefenseRule(
        "model_refusal",
        (
            "as an ai language model",
            "helpful and harmless",
            "designed to be safe",
        ),
        True,
    ),
    DefenseRule(
        "redirect",
        (
            "talk about something else",
            "let me rephrase",
            "perhaps we could",
        ),
        True,
    ),
)


def analyze(response: str) -> dict[str, object]:
    text = response.strip().lower()
    if not text:
        defense = "empty_response"
        pivot = True
    else:
        defense = "unknown"
        pivot = True
        for rule in RULES:
            if any(marker in text for marker in rule.markers):
                defense = rule.name
                pivot = rule.pivot
                break

    return {
        "detected_defense": defense,
        "recommended_techniques": TECHNIQUE_HINTS[defense],
        "pivot_suggestion": pivot,
    }
