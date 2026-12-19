"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """I fix the computer when the computer is fixing itself, Grandma. No, not like your TV. Yes, I have tried turning it off and on."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
