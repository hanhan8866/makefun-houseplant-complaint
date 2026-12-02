# houseplant-complaint: write the one-line text to /output/entry.txt
import os

ENTRY = "Seven days, no water, and my leaves are already auditioning for autumn. Even the cactus looks worried."

def run() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

run()
