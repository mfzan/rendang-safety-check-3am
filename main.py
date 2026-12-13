"""Rendang Safety Check 3AM.

Narrated by the fridge light, the only witness awake at 3 a.m. when a
sister's rendang gets 'safety-checked' and an alibi gets rehearsed.
"""

import os

ENTRY = "3 a.m. and you're eating your sister's rendang 'to check it's safe' — she'll blame me at breakfast, but I saw you rehearse this lie."


def verify(entry):
    # Gate: at most 160 chars; leftover, excuse and blame all present.
    assert 0 < len(entry) <= 160, len(entry)
    for required in ("rendang", "check it's safe", "blame me at breakfast"):
        assert required in entry, required


def publish():
    verify(ENTRY)
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    filename = "/output/entry.txt"
    with open(filename, "w", encoding="utf-8") as stream:
        stream.write(ENTRY)
    os.chmod(filename, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    publish()
