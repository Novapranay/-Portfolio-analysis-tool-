"""One command to run everything.

    python run.py --persona p0            # one case (p0, p0_old, a, b_ops, b_nps, c, d, e)
    python run.py --all                   # every case
    python run.py --all --paths 2000 --offline
    python run.py --persona d --quick     # fast smoke run (few paths, no seed/Student-t/bisection)
    python run.py --report-only smoke     # redraw figures/report/PDF of runs/smoke from saved outputs

Results land in runs/<batch>/<case>/ (report.md, proposal.pdf, figures/,
one .thinking.md and one .output.json per agent). Then:  streamlit run app.py
"""
import argparse
import sys
from pathlib import Path

from agents.orchestrator import CASES, ROOT, rebuild_report, run_batch


def main() -> int:
    ap = argparse.ArgumentParser(description="Portfolio Transition Intelligence")
    ap.add_argument("--persona", action="append", help="case id; repeat for several: " + ", ".join(CASES))
    ap.add_argument("--all", action="store_true", help="run every case")
    ap.add_argument("--paths", type=int, default=None, help="Monte Carlo paths (default settings.yaml: 5000)")
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--offline", action="store_true", help="use cached NAVs only")
    ap.add_argument("--quick", action="store_true", help="fast run: 300-path sensitivities, skips seed/t/bisection")
    ap.add_argument("--batch", default=None, help="batch folder name (default: timestamp)")
    ap.add_argument("--report-only", metavar="BATCH", default=None,
                    help="redraw figures/report/PDF for every case in runs/BATCH from saved outputs (no Monte Carlo)")
    a = ap.parse_args()
    if a.report_only:
        bdir = Path(a.report_only) if Path(a.report_only).is_dir() else ROOT / "runs" / a.report_only
        for d in sorted(p for p in bdir.iterdir() if (p / "summary.json").exists()):
            print("redrawn:", rebuild_report(d))
        return 0
    cases = list(CASES) if a.all else (a.persona or ["p0"])
    bad = [c for c in cases if c not in CASES]
    if bad:
        ap.error(f"unknown case(s) {bad}; choose from {list(CASES)}")
    batch_dir, out = run_batch(cases, a.paths, a.seed, a.offline, a.quick, a.batch)
    print(f"\nResults in {batch_dir}")
    failed = False
    for c, s in out.items():
        print(f"  {c:7s} -> {s['pick']:20s} audit {'PASSED' if s['audit_passed'] else 'FAILED'} "
              f"({s['failures']} failed, {s['warnings']} warnings)")
        failed |= not s["audit_passed"]
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
