import os

LINE = "The printer waited until my boarding pass was the only thing between me and the gate, then quietly ran out of ink, paper, and the will to live."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
