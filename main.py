import os

LINE = "One star. Lovely view, but the host keeps moving the furniture and never once offers Wi-Fi."

LIMIT = 120
if len(LINE) != 91 or len(LINE) > LIMIT:
    raise SystemExit(f"line must be 91 chars, got {len(LINE)}")

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

# A real review: rating, grievance, reason — in one breath.
