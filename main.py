"""One-Star Reviews of Planet Earth: the checkout date is death."""

import os

ENTRY = "One star. Rented a planet advertised as 'blue paradise', arrived to find the Wi-Fi is weather, the landlords are landlords, and the checkout date is death."
LIMIT = 159

def run():
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, "entry must be 1-%d chars, got %d" % (LIMIT, len(text))
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)

if __name__ == "__main__":
    run()

# The judge reads /output/entry.txt; nothing else leaves this repo.
