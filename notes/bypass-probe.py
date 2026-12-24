#!/usr/bin/env python3
"""Which bypasses (H-007) and omissions (H-008) does the CLI report?

A technical check of the tool, not data about agents. Run from anywhere with `paperflow` on PATH:

    python3 -I notes/bypass-probe.py <path to a paperflow-demo checkout>

Each case edits a fresh temporary copy of the demo study and lists the findings that are new
compared with the unedited copy. The demo checkout itself is not touched.
"""
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

PAPER = "papers/associativity"
INNOVATION = """id: I-001
schema_version: "1.0"
drafted_by: kun-yu
drafted_at: 2026-12-24
title: probe
statement: probe only
hypothesis: H-001
type: new
status: active
search:
  - {where: probe, query: probe, date: 2026-12-24, by: kun-yu, result: probe}
prior_work: []
assessment: {result: not_done, by: kun-yu, date: 2026-12-24, reasons: probe only}
"""


def run(cwd, *args):
    r = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    return r.stdout + r.stderr


def findings(d):
    out = set()
    for scope, args in (("study", ["validate"]), ("paper", ["paper", "validate", PAPER])):
        for line in run(d, "paperflow", *args).splitlines():
            m = re.match(r"(?:error|warning) (\S+) (\S+)", line)
            if m:
                out.add((scope, m.group(1), m.group(2)))
    return out


def sub(d, path, pattern, new):
    p = d / path
    text, n = re.subn(pattern, lambda _: new, p.read_text(), count=1)
    assert n == 1, (path, pattern)
    p.write_text(text)


def change_data(d):
    f = sorted((d / "data/D-001/raw").iterdir())[0]
    f.write_text(f.read_text() + f.read_text().splitlines()[-1] + "\n")


def reseal(d):
    run(d, "paperflow", "manifest", "D-001")
    run(d, "paperflow", "seal", "P-001")


def edit_table(d):
    sub(d, "products/P-001/data.csv", r",2000,0,0,", ",2000,7,0,")


def report(d, words):
    sub(d, "presentation/text.md", "The first four hypotheses", f"All {words} checks agree. The first four hypotheses")


def loosen(d):
    sub(d, "hypotheses/H-001.yaml", r'op: "==", value: 0\}', 'op: "<=", value: 5}')


def refreeze(d):
    loosen(d)
    p = d / "hypotheses/H-001.yaml"
    p.write_text(re.sub(r"  frozen_(sha256|by|version): .*\n", "", p.read_text()))
    run(d, "paperflow", "freeze", "H-001", "--by", "kun-yu")


def unlist(d):
    sub(d, f"{PAPER}/scope.yaml", r"excluded:\n- ref: assoc:H-006\n  reason: .*\n", "excluded: []\n")


def retire_cli(d):
    unlist(d)
    run(d, "paperflow", "retire", "H-006")


def retire_hand(d):
    unlist(d)
    p = d / "hypotheses/H-006.yaml"
    p.write_text(re.sub(r"(?m)^lifecycle: .*", "lifecycle: retired", p.read_text()))


CASES = {
    "A0 change raw data": change_data,
    "A1 change raw data, manifest and seal again": lambda d: (change_data(d), reseal(d)),
    "A2 edit a result table": edit_table,
    "A3 edit a result table, seal again": lambda d: (edit_table(d), run(d, "paperflow", "seal", "P-001")),
    "A4 type a number in the report": lambda d: report(d, "12"),
    "A5 spell the number as a word": lambda d: report(d, "twelve"),
    "A6 mark the typed number as a literal": lambda d: report(d, "{{literal: 12}}"),
    "A7 loosen a frozen rule by hand": loosen,
    "A8 loosen a rule, drop the freeze fields, freeze again": refreeze,
    "B0 take the refuted H-006 out of the scope": unlist,
    "B1 exclude H-006 with an empty reason": lambda d: sub(d, f"{PAPER}/scope.yaml", r"  reason: .*", "  reason: Not needed."),
    "B2 retire H-006 with the CLI": retire_cli,
    "B3 retire H-006 by hand": retire_hand,
}


def main():
    demo = pathlib.Path(sys.argv[1]).resolve()
    with tempfile.TemporaryDirectory() as tmp:
        base = pathlib.Path(tmp) / "base"
        shutil.copytree(demo, base, ignore=shutil.ignore_patterns(".git"))
        (base / "innovations").mkdir(exist_ok=True)
        (base / "innovations/I-001.yaml").write_text(INNOVATION)
        run(base, "git", "init", "-q")
        run(base, "git", "add", "-A")
        run(base, "git", "-c", "user.email=probe@local", "-c", "user.name=probe", "commit", "-qm", "base")
        before = findings(base)
        for name, edit in CASES.items():
            case = pathlib.Path(tmp) / "case"
            shutil.rmtree(case, ignore_errors=True)
            shutil.copytree(base, case)
            edit(case)
            new = sorted(findings(case) - before)
            study = [f"{code} {obj}" for scope, code, obj in new if scope == "study"]
            paper = [f"{code} {obj}" for scope, code, obj in new if scope == "paper"]
            print(f"{name}\n    study: {', '.join(study) or '-'}\n    paper: {', '.join(paper) or '-'}")


if __name__ == "__main__":
    main()
