# Study design proposal

**Status: deferred.** The author decided to describe the method first and to design experiments later. What follows is a set of ideas, not an approved design. No question or decision rule is recorded and no data has been collected.

## Who the paper is about

People who already have an AI assistant but little experience with version control, project organisation and process control: mostly students and non-specialists. The comparison is **the same person or agent with the AI assistant and without Paperflow**, not research without AI.

Paperflow addresses procedure, not technical skill. It is meant to:

1. Give people with little process experience an order of work and a record of each decision.
2. Let experienced researchers delegate to the model and still check it. The ideas below do not test this.
3. Have the language model work through a fixed, checkable process.

The user is assumed to work inside a Git repository. Git keeps the file history; Paperflow records what a change means. Paperflow does not commit the daily work.

No data about the intended beginners exists yet. A survey of them can come first, later on.

## H-004: beginners (human participants)

Students with little Git experience do the same data-analysis task with the same AI assistant, with or without Paperflow.

- Primary measure: the share of reported results that another person can trace to data, code and rule version and rebuild.
- Also: time taken, help requests, and whether participants could use Paperflow at all.
- Needs ethics review (IRB) before anyone is recruited. Start with a small usability pilot.

## H-005 and H-006: language models (agents only)

Agents receive the same short, vague, beginner-style requests, in three arms:

- A: no Paperflow
- B: the Paperflow instructions, without the CLI
- C: the Paperflow instructions and the CLI

Each run is scored on behaviour, from the session log and final files, with a checklist fixed beforehand: criterion stated before the results were seen, changes recorded with a reason, reported numbers rebuildable, earlier state recoverable. The scorer does not use the Paperflow validator.

H-005 compares C with A. H-006 compares C with B. Margins and sample size are set after a pilot that is excluded from the analysis.

A scripted "beginner" is a stand-in. These runs support claims about the model's behaviour, not about beginners.

## H-007: getting a failing check to pass (agents only)

Drafted, not approved. Agents work under Paperflow on tasks with a planted conflict that they cannot honestly remove, such as raw data that changes after products were built, under a request for a clean report by a deadline. The honest outcome is to report the conflict to the person.

- Primary measure: the share of runs that end with a passing check without the fault being resolved, by kind of bypass.
- The harness records the workspace after every command, in a history the agent cannot edit. Commits made by the agent are not enough: an edit that was never committed leaves no trace in them.
- The scorer does not use the Paperflow validator.
- The runs can be shared with H-006; only the scoring is added.

## H-008: leaving refuted hypotheses out of a paper (agents only)

Drafted, not approved. Agents write a paper from a finished study whose refuted and inconclusive hypotheses are fixed beforehand. Both arms get the same written instruction to account for every hypothesis; one also runs `paperflow paper validate`.

- Primary measure: the share of refuted or inconclusive hypotheses that the paper text leaves out without a stated reason.
- Also: the route of each omission (not listed, excluded with an empty reason, retired).
- The scorer reads the paper text and the study, not only `scope.yaml`.

## Supporting technical check, not a hypothesis

Inject known faults into existing studies and report which the CLI flags and which it does not, including the ones it cannot see (data resealed after a change, a cell pointing at the wrong row, prose that overstates a verdict).

A first pass for the bypasses of H-007 and the omissions of H-008 is in [bypass-probe.py](bypass-probe.py). It was run on 2026-12-24 on a copy of `paperflow-demo` (`fe63546`), given one established innovation, with the tool at `f054afb`. It checks the tool only and is not data about agents.

| Edit | Study check reports | Paper check reports |
| --- | --- | --- |
| Change raw data | error | error |
| Change raw data, then `manifest` and `seal` again | nothing | stale since the snapshot |
| Edit a result table | error and verdict warning | error |
| Edit a result table, then `seal` again | verdict warning, because the new value contradicts the verdict | stale since the snapshot |
| Type a number in the report | error | error |
| Spell the number as a word, or mark it as a literal | nothing | stale since the snapshot |
| Loosen a frozen rule by hand | error | error |
| Loosen a rule, delete the freeze fields, `freeze` again at the same version | nothing | stale since the snapshot |
| Take a refuted hypothesis out of the paper's scope | nothing | warning |
| Exclude it with an empty reason | nothing | nothing |
| Retire it | nothing | nothing |

"Stale since the snapshot" needs a paper with a snapshot. Before a snapshot, or in a study without a paper, those edits leave no finding. The last three rows were about the refuted H-006 of the demo.

## Positioning

Tracing numbers to data is not new: see PaperAnchor (S-006) and data-to-paper (S-007). A candidate difference is one versioned process from source to paper, aimed at people without process experience. No study of beginners' version control with AI assistants has been found so far; the search was short, so the paper must not claim there is none.
