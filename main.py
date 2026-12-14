"""Write the Funniest Excuse You Overslept With entry to /output/entry.txt."""
import os

# The excuse is built from short pieces so the file stays easy to read.
PARTS = [
    "My alarm rang, I negotiated,",
    "and somehow I became both",
    "the hostage and the ransom.",
]

ENTRY_TEXT = " ".join(PARTS)


def write_entry():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    target = os.path.join(destination, "entry.txt")
    assert 1 <= len(ENTRY_TEXT) <= 120, "entry must be 1 to 120 characters"
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
