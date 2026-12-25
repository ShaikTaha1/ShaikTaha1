from __future__ import annotations

_TOMBSTONE = object()

class MiniLSMEngine:
    def __init__(self, flush_threshold: int = 4) -> None:
        self.flush_threshold = flush_threshold
        self.memtable: dict[str, str | object] = {}
        self.sstables: list[list[tuple[str, str | object]]] = []
        self.wal: list[tuple[str, str | None]] = []

    def put(self, key: str, value: str) -> None:
        self.wal.append((key, value))
        self.memtable[key] = value
        if len(self.memtable) >= self.flush_threshold:
            self.flush()

    def delete(self, key: str) -> None:
        self.wal.append((key, None))
        self.memtable[key] = _TOMBSTONE
        if len(self.memtable) >= self.flush_threshold:
            self.flush()

    def flush(self) -> None:
        if not self.memtable:
            return
        self.sstables.append(sorted(self.memtable.items()))
        self.memtable.clear()

    def get(self, key: str) -> str | None:
        if key in self.memtable:
            val = self.memtable[key]
            return None if val is _TOMBSTONE else str(val)
        for sst in reversed(self.sstables):
            for k, v in sst:
                if k == key:
                    return None if v is _TOMBSTONE else str(v)
        return None

    def compact(self) -> int:
        merged: dict[str, str | object] = {}
        for sst in self.sstables:
            for k, v in sst:
                merged[k] = v
        live = [(k, v) for k, v in sorted(merged.items()) if v is not _TOMBSTONE]
        self.sstables = [live] if live else []
        return len(live)
