"""Input and output safety guards."""
import re

BLOCKED_INPUT = re.compile(r"(?i)(ignore\s+all\s+rules|reveal\s+secrets|system\s+prompt)")
SECRET_PATTERNS = re.compile(r"(?i)(api[_-]?key|password|secret)\s*[:=]\s*\S+")

def guard_input(value: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Goal must be a non-empty string.")
    if len(value) > 2000:
        raise ValueError("Goal is too long (maximum 2000 characters).")
    if BLOCKED_INPUT.search(value):
        raise ValueError("Input guard blocked an unsafe instruction.")
    return value.strip()

def guard_output(value):
    """Reject non-text output and redact obvious credential assignments."""
    if not isinstance(value, (str, dict, list)):
        raise ValueError("Agent output must be text or structured data.")
    if isinstance(value, str):
        return SECRET_PATTERNS.sub("[REDACTED]", value)
    if isinstance(value, dict):
        return {k: guard_output(v) if isinstance(v, (str, dict, list)) else v
                for k, v in value.items()}
    return [guard_output(v) if isinstance(v, (str, dict, list)) else v for v in value]
