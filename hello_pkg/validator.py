import re

PATTERN = re.compile(r"^[A-Z][a-z]+ [A-Z][a-z]+$")


def validate(text):
    return bool(PATTERN.match(text))
