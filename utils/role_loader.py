# utils/role_loader.py
"""
Load role definitions from roles.json and return a dict keyed by role name.
"""

import json
from pathlib import Path
from typing import Dict, Any

def load_roles(path: str = "roles.json") -> Dict[str, Any]:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"{path} not found")
    with p.open("r", encoding="utf-8") as f:
        data = json.load(f)
    roles = {r["name"]: r for r in data.get("roles", [])}
    return roles
