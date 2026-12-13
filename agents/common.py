"""Shared helpers used by every agent.

* ``ThinkingLog`` writes ``<agent>.thinking.md``: the six-section reasoning log
  from the Agent Thinking Logs doc, so each agent's work can be checked alone.
* ``save_json`` writes ``<agent>.output.json``: the numbers the next agent reads.
* ``inr`` / ``lakh`` format rupees the Indian way (12,34,567 and 12.3 L).
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import math
from dataclasses import asdict, is_dataclass
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]


# --------------------------------------------------------------------- files
def load_yaml(path: str | Path) -> dict:
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def file_sha256(path: str | Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()[:16]


def load_settings() -> dict:
    return load_yaml("config/settings.yaml")


def as_date(x) -> dt.date:
    if isinstance(x, dt.datetime):
        return x.date()
    if isinstance(x, dt.date):
        return x
    if isinstance(x, pd.Timestamp):
        return x.date()
    return dt.date.fromisoformat(str(x))


# --------------------------------------------------------------------- money
def inr(x: float | None, decimals: int = 0) -> str:
    """Format a rupee amount with Indian digit grouping: 1234567 -> ₹12,34,567."""
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "n/a"
    neg = x < 0
    x = abs(x)
    whole = int(round(x, decimals)) if decimals == 0 else int(x)
    s = str(whole)
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        groups = []
        while len(head) > 2:
            groups.insert(0, head[-2:])
            head = head[:-2]
        if head:
            groups.insert(0, head)
        s = ",".join(groups) + "," + tail
    if decimals:
        frac = f"{x - int(x):.{decimals}f}"[1:]
        s += frac
    return ("-₹" if neg else "₹") + s


def lakh(x: float | None, digits: int = 1) -> str:
    """₹ in lakh (1 lakh = 1,00,000). Crore (100 lakh) for big numbers."""
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "n/a"
    if abs(x) >= 1e7:
        return f"₹{x / 1e7:.{max(digits, 2)}f} Cr"
    return f"₹{x / 1e5:.{digits}f} L"


def pct(x: float | None, digits: int = 1) -> str:
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "n/a"
    return f"{100 * x:.{digits}f}%"


# --------------------------------------------------------------------- dates
def fy_of(d: dt.date) -> str:
    """Indian financial year label of a date: 2026-12-13 -> '2026-27'."""
    start = d.year if d.month >= 4 else d.year - 1
    return f"{start}-{str(start + 1)[-2:]}"


def fy_start(fy: str) -> dt.date:
    return dt.date(int(fy[:4]), 4, 1)


def fy_end(fy: str) -> dt.date:
    return dt.date(int(fy[:4]) + 1, 3, 31)


def next_fy(fy: str) -> str:
    y = int(fy[:4]) + 1
    return f"{y}-{str(y + 1)[-2:]}"


def years_between(a: dt.date, b: dt.date) -> float:
    return (b - a).days / 365.25


def add_months(d: dt.date, n: int) -> dt.date:
    m = d.month - 1 + n
    y = d.year + m // 12
    m = m % 12 + 1
    day = min(d.day, [31, 29 if y % 4 == 0 and (y % 100 != 0 or y % 400 == 0) else 28,
                      31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1])
    return dt.date(y, m, day)


# --------------------------------------------------------------------- json
def to_jsonable(obj: Any) -> Any:
    """Turn numpy / pandas / dates / pydantic objects into plain JSON types."""
    if hasattr(obj, "model_dump"):
        return to_jsonable(obj.model_dump(mode="json"))
    if is_dataclass(obj) and not isinstance(obj, type):
        return to_jsonable(asdict(obj))
    if isinstance(obj, dict):
        return {str(k): to_jsonable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple, set)):
        return [to_jsonable(v) for v in obj]
    if isinstance(obj, pd.DataFrame):
        return to_jsonable(obj.reset_index(drop=False).to_dict(orient="records")
                           if not isinstance(obj.index, pd.RangeIndex)
                           else obj.to_dict(orient="records"))
    if isinstance(obj, pd.Series):
        return to_jsonable(obj.to_dict())
    if isinstance(obj, (np.integer,)):
        return int(obj)
    if isinstance(obj, (np.floating,)):
        v = float(obj)
        return None if math.isnan(v) or math.isinf(v) else v
    if isinstance(obj, float):
        return None if math.isnan(obj) or math.isinf(obj) else obj
    if isinstance(obj, (np.bool_,)):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return to_jsonable(obj.tolist())
    if isinstance(obj, (dt.date, dt.datetime, pd.Timestamp)):
        return obj.isoformat()[:10] if not isinstance(obj, dt.datetime) else obj.isoformat()
    if isinstance(obj, Path):
        return str(obj)
    return obj


def save_json(path: str | Path, obj: Any) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(to_jsonable(obj), f, indent=2, ensure_ascii=False)
    return path


def read_json(path: str | Path) -> Any:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


# --------------------------------------------------------------------- logs
def md_table(headers: list[str], rows: list[list[Any]]) -> str:
    def cell(v):
        s = "" if v is None else str(v)
        return s.replace("|", "\\|").replace("\n", " ")
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    out += ["| " + " | ".join(cell(v) for v in r) + " |" for r in rows]
    return "\n".join(out)


class ThinkingLog:
    """The reasoning log every agent writes, following the common template:

    1. Inputs received  2. Assumptions made  3. Reasoning steps
    4. Self-checks      5. Output summary    6. Warnings and open issues
    plus agent-specific extra sections and the manual validation checklist.
    """

    def __init__(self, code: str, name: str, run_id: str):
        self.code, self.name, self.run_id = code, name, run_id
        self.inputs: list[str] = []
        self.assumptions: list[str] = []
        self.steps: list[str] = []
        self.checks: list[dict] = []
        self.outputs: list[str] = []
        self.warnings: list[str] = []
        self.extra: list[tuple[str, str]] = []

    # -- writers ------------------------------------------------------------
    def input(self, text: str):
        self.inputs.append(text)

    def assume(self, text: str, where: str | None = None):
        self.assumptions.append(text + (f" *(set in `{where}`)*" if where else ""))

    def step(self, text: str):
        self.steps.append(text)

    def check(self, name: str, expected: Any, got: Any, passed: bool,
              severity: str = "fail", field: str | None = None) -> bool:
        """Record a self-check. severity='fail' stops the run in A10; 'warn' does not."""
        self.checks.append({"check": name, "expected": expected, "got": got,
                            "passed": bool(passed), "severity": severity,
                            "agent": self.code, "field": field})
        return bool(passed)

    def output(self, text: str):
        self.outputs.append(text)

    def warn(self, text: str):
        self.warnings.append(text)

    def section(self, title: str, markdown: str):
        self.extra.append((title, markdown))

    # -- reading ------------------------------------------------------------
    @property
    def failed(self) -> list[dict]:
        return [c for c in self.checks if not c["passed"] and c["severity"] == "fail"]

    def render(self) -> str:
        today = dt.date.today().isoformat()
        L = [f"# {self.code} {self.name} · run `{self.run_id}` · {today}", ""]
        L += ["## 1. Inputs received", *(f"- {x}" for x in self.inputs or ["(none)"]), ""]
        L += ["## 2. Assumptions made", *(f"- {x}" for x in self.assumptions or ["(none)"]), ""]
        L += ["## 3. Reasoning steps", *(f"{i}. {x}" for i, x in enumerate(self.steps, 1)), ""]
        L += ["## 4. Self-checks"]
        if self.checks:
            rows = [[c["check"], c["expected"], c["got"],
                     "PASS" if c["passed"] else ("FAIL" if c["severity"] == "fail" else "WARN")]
                    for c in self.checks]
            L += [md_table(["Check", "Expected", "Got", "Pass?"], rows)]
        else:
            L += ["(none)"]
        L += ["", "## 5. Output summary", *(f"- {x}" for x in self.outputs or ["(none)"]), ""]
        L += ["## 6. Warnings and open issues", *(f"- {x}" for x in self.warnings or ["(none)"]), ""]
        for title, md in self.extra:
            L += [f"## {title}", md, ""]
        from .checklists import CHECKLISTS  # local import avoids a cycle
        items = CHECKLISTS.get(self.code)
        if items:
            L += ["## Validation checklist (tick by hand)",
                  "Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.", ""]
            L += [f"- [ ] {x}" for x in items]
            L += [""]
        return "\n".join(L)

    def write(self, run_dir: str | Path) -> Path:
        run_dir = Path(run_dir)
        run_dir.mkdir(parents=True, exist_ok=True)
        slug = self.code.lower()
        p = run_dir / f"{slug}_{self.name.lower().replace(' ', '_').replace('-', '_')}.thinking.md"
        p.write_text(self.render(), encoding="utf-8")
        return p


def agent_file_stem(code: str, name: str) -> str:
    return f"{code.lower()}_{name.lower().replace(' ', '_').replace('-', '')}"


# ---------------------------------------------------------------- plain words for clients (reporter and dashboard)
PLAIN = {"stay": "Stay as you are", "advisor_full_switch": "The advisor's full switch",
         "new_money_only": "Keep what you have; send new savings to the new plan",
         "selective_switch": "Switch only what pays for itself", "tax_smart": "Tax-smart switch (exit calendar)",
         "chunked": "Switch in chunks", "same_fund_direct": "Same funds, direct plans (keep the managers)"}

# sensitivity labels (A9) in plain words
PRETTY = {"alpha +1%": "the active fund beating the index by 1% a year", "alpha -1%": "the active fund lagging by 1%",
          "equity -2%": "equity returns 2% lower", "equity +2%": "equity returns 2% higher",
          "inflation +1%": "inflation 1% higher", "inflation -1%": "inflation 1% lower",
          "retire 3y earlier": "retiring 3 years earlier", "retire 3y later": "retiring 3 years later",
          "LTCG 15%": "LTCG tax rising to 15%", "slab +5 pts": "slab rates 5 points higher", "seed 43": "a new random seed"}
