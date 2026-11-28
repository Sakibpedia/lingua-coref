import re

PRONOUN_GENDER = {"he": "male", "she": "female", "it": "neutral", "they": "neutral"}
MALE_HINTS = {"he", "him", "his", "man", "men", "boy", "father", "john", "alice"}
FEMALE_HINTS = {"she", "her", "woman", "women", "girl", "mother", "mary", "alice"}
WORD = re.compile(r"[A-Za-z]+")


def _gender(word: str) -> str | None:
    lowered = word.lower()
    if lowered in MALE_HINTS:
        return "male"
    if lowered in FEMALE_HINTS:
        return "female"
    return None


def resolve(sentence: str) -> dict[str, str]:
    """Map pronouns in a sentence to their best antecedent."""
    words = WORD.findall(sentence)
    candidates: list[str] = []
    resolved: dict[str, str] = {}
    for index, word in enumerate(words):
        lowered = word.lower()
        if lowered in PRONOUN_GENDER and candidates:
            wanted = PRONOUN_GENDER[lowered]
            match = None
            for candidate in reversed(candidates):
                gender = _gender(candidate)
                if gender is None or gender == wanted:
                    match = candidate
                    break
            if match is None:
                match = candidates[-1]
            resolved.setdefault(lowered, match)
        elif word[0].isupper() or lowered in MALE_HINTS | FEMALE_HINTS:
            if lowered not in PRONOUN_GENDER:
                candidates.append(word)
    return resolved
