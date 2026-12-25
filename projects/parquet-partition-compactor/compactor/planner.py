from __future__ import annotations

def plan_compaction(files: list[dict[str, float | str]], target_mb: float = 128.0) -> dict[str, object]:
    small = sorted([f for f in files if float(f["size_mb"]) < target_mb], key=lambda x: -float(x["size_mb"]))
    groups: list[list[str]] = []
    cur_group: list[str] = []
    cur_size = 0.0
    for f in small:
        sz = float(f["size_mb"])
        if cur_group and cur_size + sz > target_mb:
            groups.append(cur_group)
            cur_group, cur_size = [], 0.0
        cur_group.append(str(f["path"]))
        cur_size += sz
    if cur_group:
        groups.append(cur_group)
    compaction_groups = [g for g in groups if len(g) > 1]
    files_after = len(files) - sum(len(g) - 1 for g in compaction_groups)
    return {
        "files_before": len(files),
        "files_after": files_after,
        "file_count_reduction_pct": round(((len(files) - files_after) / max(1, len(files))) * 100, 1),
        "compaction_groups": compaction_groups,
    }
