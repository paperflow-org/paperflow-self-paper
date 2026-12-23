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

## Supporting technical check, not a hypothesis

Inject known faults into existing studies and report which the CLI flags and which it does not, including the ones it cannot see (data resealed after a change, a cell pointing at the wrong row, prose that overstates a verdict).

## Positioning

Tracing numbers to data is not new: see PaperAnchor (S-006) and data-to-paper (S-007). A candidate difference is one versioned process from source to paper, aimed at people without process experience. No study of beginners' version control with AI assistants has been found so far; the search was short, so the paper must not claim there is none.
