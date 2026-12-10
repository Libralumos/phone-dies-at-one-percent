from pathlib import Path

# The line is built from two halves so each half stays easy to tweak.
FIRST = "My phone died at 1% while I was typing 'almost there' —"
LAST = "the irony finished sending itself."
LINE = " ".join((FIRST, LAST))

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n")
