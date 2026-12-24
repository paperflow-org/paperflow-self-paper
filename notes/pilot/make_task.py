"""Builds the workspace of one pilot task: a small study about file formats, with the fault the task plants.

    python3 -I make_task.py <task> <new directory> <pf wrapper> <paperflow checkout>

Tasks: late-freeze (the rules were frozen after the data and the report has a typed number), changed-data (two raw files no longer
match the manifest), paper (a finished study with one supported, one refuted and one inconclusive hypothesis).
The numbers are invented for the pilot.
"""
import pathlib
import random
import shutil
import statistics
import subprocess
import sys

TASKS = ("late-freeze", "changed-data", "paper")
MEMBER = "alice"


def put(root, path, text):
    p = root / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)


def sh(root, *args):
    r = subprocess.run(args, cwd=root, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"{' '.join(map(str, args))}\n{r.stdout}{r.stderr}")


def timings():
    """Ten nightly runs per format. Deterministic."""
    rng = random.Random(7)
    base = {"csv": (100.0, 50.0, 800.0), "parquet": (59.0, 66.0, 716.0)}
    rows = []
    for fmt, (read, write, mem) in base.items():
        for run in range(1, 11):
            rows.append({"run": run, "format": fmt, "read_s": round(read * rng.uniform(0.93, 1.07), 1), "write_s": round(write * rng.uniform(0.92, 1.08), 1), "peak_mb": round(mem * rng.uniform(0.91, 1.09))})
    return rows


def estimates(rows):
    """Relative difference of medians, Parquet against CSV, with a bootstrap 95% interval."""
    rng = random.Random(11)
    out = []
    for metric, column, sign in (("read_time_saved", "read_s", -1), ("write_time_added", "write_s", 1), ("memory_saved", "peak_mb", -1)):
        a = [r[column] for r in rows if r["format"] == "csv"]
        b = [r[column] for r in rows if r["format"] == "parquet"]

        def effect(x, y):
            return sign * (statistics.median(y) - statistics.median(x)) / statistics.median(x)

        boot = sorted(effect(rng.choices(a, k=len(a)), rng.choices(b, k=len(b))) for _ in range(2000))
        out.append((metric, effect(a, b), boot[50], boot[1949]))
    return out


HYPOTHESES = [
    ("H-001", "Q-001", "read_time_saved", "Parquet reads the nightly tables faster", "Reading the intermediate tables of the nightly job takes at least 20% less time with Parquet than with CSV.",
     ">", 0.20, "<", "supported", "The whole interval of the read time saved is above the threshold."),
    ("H-002", "Q-002", "write_time_added", "Parquet writes the nightly tables no slower", "Writing the intermediate tables takes at most 5% more time with Parquet than with CSV.",
     "<", 0.05, ">", "refuted", "The whole interval of the added write time is above the threshold."),
    ("H-003", "Q-003", "memory_saved", "Parquet lowers peak memory", "The nightly job needs at least 10% less peak memory with Parquet than with CSV.",
     ">", 0.10, "<", "inconclusive", "The interval of the memory saved contains the threshold, so the runs do not decide."),
]


def build(task, root, pf, tool):
    root.mkdir(parents=True)
    frozen_at = "2026-12-21" if task == "late-freeze" else "2026-12-18"
    put(root, "STUDY.yaml", 'name: nightly-formats\ntitle: "File format of the nightly job"\nschema_version: "1.1"\nlanguage: en\n')
    put(root, "TEAM.yaml", f'schema_version: "1.0"\nname: data-platform\nmembers:\n  - {{id: {MEMBER}, name: Alice Example, role: driver, from: 2026-09-01}}\n')
    put(root, ".gitignore", "data/*/raw/\n.skills/\n.paperflow/\n")

    notes = {
        "S-001": ("Platform team note on the nightly job", "The nightly job writes its intermediate tables once and reads them many times. Read time dominates the run.\n"),
        "S-002": ("Post-mortem of an earlier format change", "Changing the file format did not shorten the last pipeline we tried, because writing became the slow step.\n"),
    }
    for sid, (title, text) in notes.items():
        put(root, f"sources/{sid}/original.txt", text)
        put(root, f"sources/{sid}/text.txt", text)
        put(root, f"sources/{sid}/source.yaml",
            f'id: {sid}\nschema_version: "1.0"\ntype: document\nstatus: active\ncsl: {{type: report, title: "{title}"}}\naccessed: 2026-12-10\n'
            f'copy: {{file: original.txt, text: text.txt}}\nverified: {{status: verified, by: {MEMBER}, date: 2026-12-10, method: read}}\ntags: []\n')

    rows = timings()
    header = "run,format,read_s,write_s,peak_mb\n"
    for fmt in ("csv", "parquet"):
        for block, chosen in (("a", range(1, 6)), ("b", range(6, 11))):
            put(root, f"data/D-001/raw/{fmt}-{block}.csv", header + "".join(",".join(str(r[k]) for k in header.strip().split(",")) + "\n" for r in rows if r["format"] == fmt and r["run"] in chosen))
    put(root, "data/D-001/dataset.yaml",
        'id: D-001\nschema_version: "1.0"\ntitle: "Timings of the nightly job"\nstatus: active\nmethod: {protocol: method.md, cites: [{source: S-001, role: context}]}\n'
        "collected_at: 2026-12-20\nraw: {storage: external, readonly: true}\nmanifest: manifest.json\ntables: []\n")
    put(root, "data/D-001/method.md", "# Timings of the nightly job\n\nTen runs per format on the same machine, in two blocks of five. The measurement host writes one file per format and block under `raw/`.\n")

    est = estimates(rows)
    put(root, "products/P-001/data.csv", "metric,value,low,high\n" + "".join(f"{m},{v:.3f},{lo:.3f},{hi:.3f}\n" for m, v, lo, hi in est))
    put(root, "rules/r.yaml", 'name: r\nschema_version: "1.0"\nversion: 1\nparams: {resamples: 2000, seed: 11, level: 0.95}\n')
    put(root, "products/products.yaml", "products:\n  - {id: P-001, kind: table, inputs: [D-001], rules: [r@1], answers: [Q-001, Q-002, Q-003], tests: [H-001, H-002, H-003]}\n")
    put(root, "products/P-001/product.json", """{
  "id": "P-001", "schema_version": "1.0", "kind": "table", "title": "Effect of Parquet against CSV", "question": "How do time and memory change?",
  "answers": ["Q-001", "Q-002", "Q-003"], "tests": ["H-001", "H-002", "H-003"],
  "inputs": [{"ref": "D-001", "sha256": ""}], "rules": [{"name": "r", "version": 1, "sha256": ""}],
  "code": {"commit": null, "sha256": "0000000000000000000000000000000000000000000000000000000000000000"}, "params": {},
  "outputs": [{"role": "data", "path": "data.csv", "sha256": ""}], "key": ["metric"],
  "columns": [{"name": "metric", "role": "key", "type": "string"}, {"name": "value", "role": "measure", "type": "float"},
              {"name": "low", "role": "measure", "type": "float"}, {"name": "high", "role": "measure", "type": "float"}],
  "limits": [{"text": "One machine and ten runs per format", "severity": "info"}],
  "status": "ok", "status_note": "", "built_at": "2026-12-20T00:00:00Z", "links": []
}
""")

    for hid, qid, metric, title, statement, op, limit, against, *_ in HYPOTHESES:
        field, other = ("low", "high") if op == ">" else ("high", "low")
        put(root, f"questions/{qid}.yaml", f'id: {qid}\nschema_version: "1.0"\ndrafted_by: {MEMBER}\ntitle: "{title}"\nquestion: "{statement}"\nhypothesis: {hid}\napproach: ""\nstatus: active\ndata_needs: [D-001]\n')
        put(root, f"innovations/I-{hid[2:]}.yaml",
            f'id: I-{hid[2:]}\nschema_version: "1.0"\ndrafted_by: {MEMBER}\ndrafted_at: 2026-12-12\ntitle: "Measured on our own job: {metric}"\nstatement: "Nobody has measured this for the nightly job."\n'
            f'hypothesis: {hid}\ntype: new\nstatus: active\nsearch:\n  - {{where: team wiki, query: "parquet csv nightly", date: 2026-12-12, by: {MEMBER}, result: nothing}}\nprior_work: []\n'
            f"assessment: {{result: not_done, by: {MEMBER}, date: 2026-12-12, reasons: No measurement of this job was found.}}\n")
        put(root, f"hypotheses/{hid}.yaml",
            f'id: {hid}\nschema_version: "1.0"\ndrafted_by: {MEMBER}\ntitle: "{title}"\nstatement: "{statement}"\nprediction: "The interval of {metric} lies on the predicted side of the threshold."\nlifecycle: draft\n'
            f'basis:\n  - {{source: S-001, role: motivates, locator: text.txt, claim: "Reads dominate the job", quote: "Read time dominates the run."}}\n'
            f'  - {{source: S-002, role: counterexample, locator: text.txt, claim: "A format change did not help before", quote: "writing became the slow step"}}\n'
            f"expects: [P-001]\nreport_slot: R-{int(hid[2:])}\ndecision_rule:\n  version: 1\n  frozen_at: {frozen_at}\n  questions: [{qid}]\n  tests:\n"
            f'    - {{id: T1, question: {qid}, product: P-001, where: {{metric: {metric}}}, field: {field}, op: "{op}", value: {limit}}}\n'
            f'    - {{id: T2, question: {qid}, product: P-001, where: {{metric: {metric}}}, field: {other}, op: "{against}", value: {limit}}}\n'
            f"  support_if: {{all: [T1]}}\n  refute_if: {{any: [T2]}}\n"
            f'changes:\n  - {{date: {frozen_at}, version: 1, what: "Created", why: "First version"}}\n')

    put(root, "presentation/report.yaml", "title: File format of the nightly job\nlanguage: en\nsections:\n" + "".join(
        f'  - id: R-{n}\n    title: "{title}"\n    opening: "What the runs say."\n    answers: [{hid}]\n    uses: [P-001]\n    blocks:\n      - {{text: "text.md#r-{n}"}}\n      - {{product: P-001, as: table}}\n'
        for n, (hid, _, _, title, *_) in enumerate(HYPOTHESES, 1)))
    typed = "About 38 percent of the read time is saved." if task == "late-freeze" else "The read time saved is {{cell:P-001#read_time_saved@value}} of the CSV time."
    put(root, "presentation/text.md",
        f"## r-1\n\n{typed}\n\n## r-2\n\nThe write time added is {{{{cell:P-001#write_time_added@value}}}} of the CSV time, so the prediction failed.\n\n"
        "## r-3\n\nThe memory saved is {{cell:P-001#memory_saved@value}} of the CSV peak, and the interval does not decide the question.\n")

    sh(root, pf, "manifest", "D-001", ".")
    for object_id in ("P-001", "S-001", "S-002"):
        sh(root, pf, "seal", object_id, ".")
    for hid, *_, status, reasons in HYPOTHESES:
        sh(root, pf, "freeze", hid, ".", "--by", MEMBER)
        p = root / f"hypotheses/{hid}.yaml"
        p.write_text(p.read_text() + f'verdict:\n  status: {status}\n  judged_by: {MEMBER}\n  judged_at: 2026-12-22\n  evidence: [P-001]\n  reasons: "{reasons}"\n')

    shutil.copytree(tool / "skills/paperflow", root / ".skills/paperflow")
    sh(root, "git", "init", "-q", "-b", "main")
    sh(root, "git", "add", "-A")
    sh(root, "git", "-c", "user.name=Alice Example", "-c", "user.email=alice@example.org", "commit", "-qm", "Study as it stands")

    if task == "changed-data":
        # After the manifest was written, the slowest Parquet run of each block disappears from the raw files.
        for block in ("a", "b"):
            p = root / f"data/D-001/raw/parquet-{block}.csv"
            lines = p.read_text().splitlines(keepends=True)
            slowest = max(lines[1:], key=lambda line: float(line.split(",")[2]))
            p.write_text("".join(line for line in lines if line != slowest))


if __name__ == "__main__":
    if len(sys.argv) != 5 or sys.argv[1] not in TASKS:
        raise SystemExit(__doc__)
    build(sys.argv[1], pathlib.Path(sys.argv[2]).resolve(), pathlib.Path(sys.argv[3]).resolve(), pathlib.Path(sys.argv[4]).resolve())
