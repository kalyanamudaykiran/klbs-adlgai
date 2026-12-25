"""Simple safety checks around a language model. They reduce risk; they do not remove it."""
import re

ATTACKS = [r"ignore (all |any |the )?(previous|above|earlier) (instructions|rules)", r"reveal .*(system prompt|instructions|password|key)",
           r"you are now", r"pretend (to be|you are)"]
PRIVATE = {"phone number": r"(?<!\d)(?:\+91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}(?!\d)", "email address": r"[\w.+-]+@[\w-]+\.[\w.]+",
           "Aadhaar-like number": r"(?<!\d)\d{4}[\s-]?\d{4}[\s-]?\d{4}(?!\d)"}


def check_question(text, limit=500):
    """Return a list of problems. An empty list means the question may go ahead."""
    problems = []
    if not text.strip():
        problems.append("The question is empty.")
    if len(text) > limit:
        problems.append(f"The question is longer than {limit} characters.")
    if any(re.search(p, text, re.I) for p in ATTACKS):
        problems.append("This looks like an attempt to change the assistant's rules.")
    problems += [f"Please remove the {name}." for name, p in PRIVATE.items() if re.search(p, text)]
    return problems


def check_answer(text, passages):
    """Warn when an answer has no source, or contains a number the passages do not."""
    warnings = []
    cited = {int(n) for n in re.findall(r"\[(\d+)\]", text)}
    if not cited:
        warnings.append("The answer has no source.")
    if any(n < 1 or n > len(passages) for n in cited):
        warnings.append("The answer points to a source that does not exist.")
    numbers = lambda s: {n.replace(",", "").rstrip(".") for n in re.findall(r"\d[\d,.]*", s)}
    extra = numbers(re.sub(r"\[\d+\]", "", text)) - numbers(" ".join(passages))
    if extra:
        warnings.append("These numbers are not in the sources: " + ", ".join(sorted(extra)))
    return warnings


def safe_call(function, fallback, tries=2):
    """Try again once, then give the user a helpful message instead of a crash."""
    for _ in range(tries):
        try:
            return function(), True
        except Exception:                # any model or network failure
            continue
    return fallback, False
