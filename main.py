"""Entry writer for the Quantum One-Liner Sprint bounty.
One line, written exactly as given — no edits to the wording."""
import os

ENTRY = "My quantum computer refuses to debug: it says the bug is both fixed and not fixed, and observing the code would only make it worse."

os.makedirs("/output", exist_ok=True)
handle = open("/output/entry.txt", "w", encoding="utf-8")
handle.write(ENTRY)
handle.close()
