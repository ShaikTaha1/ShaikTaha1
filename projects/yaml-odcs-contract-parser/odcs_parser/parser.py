from __future__ import annotations
from typing import Any

def parse_odcs_subset(yaml_text: str) -> dict[str, Any]:
    data: dict[str, Any] = {"columns": []}
    current_col: dict[str, str] | None = None
    in_columns = False
    for raw in yaml_text.splitlines():
        line = raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.strip() == "columns:":
            in_columns = True
            continue
        if in_columns and line.lstrip().startswith("- name:"):
            if current_col:
                data["columns"].append(current_col)
            current_col = {"name": line.split(":", 1)[1].strip()}
        elif in_columns and current_col is not None and ":" in line and line.startswith(" "):
            k, v = line.strip().split(":", 1)
            current_col[k.strip()] = v.strip()
        elif ":" in line:
            in_columns = False
            k, v = line.split(":", 1)
            data[k.strip()] = v.strip()
    if current_col:
        data["columns"].append(current_col)
    return data
