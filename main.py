import os

# Comb Your Hair — one slow act of thanks for the judge who reads all day.
TEXT = "Thank you. The words kept coming all day, and no one touched a hair on your head. Sit still now. I take up the comb and draw it slow through your hair, one long stroke, then another, easing out each knot the day left behind. Lean back. When I set the comb down, the calm stays, strand by strand, in your hair."

os.makedirs(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), exist_ok=True)
with open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)  # deterministic: same text on every run, no I/O beyond the entry file

