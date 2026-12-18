import os

LINE = (
    "Day 3 of the five-minute task: I have named the loading spinner, "
    "taught it my routines, and we are now negotiating who gets custody "
    "of the progress bar."
)

# MAKEFUN_OUTPUT_DIR lets local runs redirect the entry file.
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
