import os

PITCH = "SNOOZE ($ZZZ): the only memecoin that pumps while you sleep, so your bags grow during the exact hours you can't panic-sell them."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(PITCH)
