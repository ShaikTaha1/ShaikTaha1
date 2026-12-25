from __future__ import annotations
import hashlib, math

class HyperLogLog:
    def __init__(self, p: int = 10) -> None:
        if not (4 <= p <= 16):
            raise ValueError("Precision p must be in [4, 16]")
        self.p = p
        self.m = 1 << p
        self.registers = [0] * self.m
        self.alpha = 0.7213 / (1.0 + 1.079 / self.m)

    def add(self, item: str) -> None:
        h = int.from_bytes(hashlib.sha256(item.encode("utf-8")).digest()[:8], "big")
        idx = h >> (64 - self.p)
        rem = h & ((1 << (64 - self.p)) - 1)
        rank = (64 - self.p) - rem.bit_length() + 1 if rem > 0 else (64 - self.p + 1)
        if rank > self.registers[idx]:
            self.registers[idx] = rank

    def count(self) -> float:
        est = self.alpha * (self.m ** 2) / sum(2.0 ** -r for r in self.registers)
        zeros = self.registers.count(0)
        if est <= 2.5 * self.m and zeros > 0:
            est = self.m * math.log(self.m / zeros)
        return round(est, 1)
