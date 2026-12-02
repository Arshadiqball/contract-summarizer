"""Extract labeled fields from a document."""
from __future__ import annotations

REQUIRED = ['parties', 'end', 'payment']

def parse(text: str) -> dict:
    found = {}
    for line in text.splitlines():
        if ":" not in line:
            continue
        key, value = [part.strip() for part in line.split(":", 1)]
        name = key.lower()
        if name in REQUIRED and value:
            found[name] = value
    missing = [name for name in REQUIRED if name not in found]
    if missing:
        raise ValueError("missing " + ", ".join(missing))
    return found

def main() -> None:
    print(parse("""parties: sample-parties
end: sample-end
payment: sample-payment"""))

if __name__ == "__main__":
    main()
