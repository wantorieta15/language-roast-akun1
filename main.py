import os

ENTRY = (
    "Python: the only language where a misplaced tab is a felony "
    "and the interpreter needs a coffee break just to add two numbers."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod(path, 0o644)
