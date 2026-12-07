import os

# A quantum joke: two states at once, zero certainty.
line = "My quantum computer is in a superposition of working and broken, and Schrödinger's cat is the only one on support who believes both."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as handle:
    handle.write(line)
