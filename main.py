import os

ENTRY = """The company rolled out an AI tool to save us time, so we scheduled training on it, a follow-up, and a committee to review its impact on our time."""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
