"""Offline fictional decision helper: Sovereignty checker."""
from dataclasses import dataclass

@dataclass
class Signal:
    name: str
    score: int
    weight: int = 1

def evaluate(signals):
    if not signals:
        raise ValueError("signals required")
    for s in signals:
        if not 0 <= s.score <= 100 or s.weight <= 0:
            raise ValueError("invalid signal")
    total = sum(s.weight for s in signals)
    weighted = round(sum(s.score * s.weight for s in signals) / total, 1)
    weakest = min(signals, key=lambda s: s.score)
    verdict = "READY" if weighted >= 70 and weakest.score >= 40 else "NOT READY"
    return {"score": weighted, "weakest": weakest.name, "verdict": verdict}

def gate(signals):
    return evaluate(signals)["verdict"] == "READY"
