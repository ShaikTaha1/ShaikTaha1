from __future__ import annotations


class MetricsRegistry:
    def __init__(self) -> None:
        self._counters: dict[tuple[str, tuple[tuple[str, str], ...]], float] = {}
        self._gauges: dict[tuple[str, tuple[tuple[str, str], ...]], float] = {}

    def inc(self, name: str, value: float = 1.0, **labels: str) -> None:
        key = (name, tuple(sorted(labels.items())))
        self._counters[key] = self._counters.get(key, 0.0) + value

    def set_gauge(self, name: str, value: float, **labels: str) -> None:
        key = (name, tuple(sorted(labels.items())))
        self._gauges[key] = float(value)

    @staticmethod
    def _fmt(name: str, lbls: tuple[tuple[str, str], ...], val: float) -> str:
        if not lbls:
            return f"{name} {val}"
        joined = ",".join(f'{k}="{v}"' for k, v in lbls)
        return f"{name}{{{joined}}} {val}"

    def render(self) -> str:
        lines: list[str] = []
        for (name, lbls), val in sorted(self._counters.items()):
            lines.append(f"# TYPE {name} counter")
            lines.append(self._fmt(name, lbls, val))
        for (name, lbls), val in sorted(self._gauges.items()):
            lines.append(f"# TYPE {name} gauge")
            lines.append(self._fmt(name, lbls, val))
        return "\n".join(lines) + ("\n" if lines else "")
