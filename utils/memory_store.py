# utils/memory_store.py
from pathlib import Path
import json
from datetime import datetime
from typing import List, Dict, Any

MEMORY_DIR = Path("memory")
MEMORY_DIR.mkdir(exist_ok=True)

def append_to_role_log(role_name: str, speaker: str, text: str) -> None:
    """
    Append a single JSONL line to memory/<role_name>.jsonl
    """
    fname = MEMORY_DIR / f"{role_name}.jsonl"
    entry = {"ts": datetime.utcnow().isoformat(), "speaker": speaker, "text": text}
    with open(fname, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")

def load_role_history(role_name: str, max_lines: int = 40) -> List[Dict[str, Any]]:
    """
    Return the last max_lines entries (most recent) from the role log.
    """
    fname = MEMORY_DIR / f"{role_name}.jsonl"
    if not fname.exists():
        return []
    lines = []
    with open(fname, "r", encoding="utf-8") as f:
        for line in f:
            try:
                lines.append(json.loads(line))
            except Exception:
                continue
    return lines[-max_lines:]
