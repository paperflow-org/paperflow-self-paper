## ps-1

AI assistants let people run an analysis and write a report even when they have little experience of research. In a study of graduate students who used a language model for data analysis, technical experience still predicted who did well when they had ample time. Under time pressure the gap was smaller {{cite:pf:S-010}}. An assistant can produce a finished text. The process behind the text is easy to lose: what the question was, when the criterion for an answer was chosen, which data gave a number, and why something changed.

The problem is not limited to beginners. Agent-written papers can disagree with their own files {{cite:pf:S-003}}. References that do not exist have become more common since language models spread {{cite:pf:S-004}}. In an early sample of preregistered studies in psychology, many departed from their plans without saying so {{cite:pf:S-005}}.

Paperflow addresses the procedural part of this problem. It gives the work an order, a place for each decision, and checks on its records that a program can run. It does not teach statistics or programming. It does not decide whether a question is worth asking or whether a conclusion is right. Its intended users work with an AI assistant and have little experience of version control, project organisation or process control. It is also meant to let experienced researchers hand work to a model and still check it.

This paper describes the method. It reports no evaluation yet.

## ps-2

Paperflow borrows from several lines of work. This section says what each one does and where Paperflow differs. The search behind it was not systematic.

**Provenance models.** PROV is a general model of the entities, activities and people behind a piece of data {{cite:pf:S-012}}. Paperflow records a smaller, fixed set of links for one kind of work. It does not export PROV.

**Workflow systems.** Snakemake describes an analysis as steps and can run it from raw data to plots {{cite:pf:S-013}}. DVC compares file hashes and reports which stages and outputs of a pipeline have changed {{cite:pf:S-039}}. Paperflow does not run any analysis. It records what was built from what, and reports a product as stale when its data or rule has changed. Detecting stale results is therefore not new. Paperflow does not replace these tools, and a study can use one of them to build its products.

**Traceable research papers.** StatTag places statistical output in a Word document and updates it by running the analysis code again {{cite:pf:S-038}}. data-to-paper is a platform that leads language-model agents through research step by step, traces how information flows into the paper and lets a person step in {{cite:pf:S-007}}. PaperAnchor recomputes the numbers of a paper while an agent edits it {{cite:pf:S-006}}. Paperflow also ties numbers to results, but it does not recompute them. On this point StatTag and PaperAnchor go further. Unlike a platform that runs the research, Paperflow is a set of records and checks that is used with an assistant the user already has.

**Structured research artifacts and integrity checks.** The Agent-Native Research Artifact protocol replaces the narrative paper with a package in which claims are tied to experiments, code and evidence, and its first level of review checks structure and references by program {{cite:pf:S-033}}. MedSci Skills gates the stages of clinical manuscript writing with deterministic checks, among them checks of numbers against source tables {{cite:pf:S-035}}. Study contracts bind the choices approved before a study runs to the recorded evidence of the run, and propose that only an authenticated person can approve them {{cite:pf:S-034}}. Paperflow's records and checks overlap with all three. On approval, study contracts are stricter, because Paperflow records a declared name and does not authenticate it. Paperflow is organised around one path: from a hypothesis and its criterion to a verdict, and then to a paper.

**Preregistration.** Preregistration records research decisions in a public, third-party repository before the data can influence them {{cite:pf:S-005}}. Paperflow borrows the idea of fixing the criterion first. Its fingerprint of a rule is kept with the study itself. It shows that a rule changed, but it is not independent proof of when the rule was written. Science Superpowers already puts preregistration into a coding agent's instructions, with a script that checks in the Git history that no result file was committed before the registration {{cite:pf:S-015}}. This is close to Paperflow's first principle. Its check of the order is stronger than Paperflow's, which compares recorded dates. In its author's own test with agents, more of the numbers in reports could be traced to saved outputs, but wrong headlines were not prevented {{cite:pf:S-015}}.

**Structured processes for coding agents.** Spec Kit leads a coding agent from a specification to a plan, tasks and code {{cite:pf:S-014}}. Science Superpowers, described above, brings such a process to research. So does Academic Research Skills, which takes a paper through stages, waits for the person's confirmation at each one and runs integrity checks {{cite:pf:S-040}}. Paperflow's records are about claims, data, rules and verdicts. ContextCov turns the written instructions of a software repository into executable checks, and reports higher compliance than when the agent only reads the instructions {{cite:pf:S-036}}. Whether Paperflow's checks have a similar effect on research steps has not been tested.

**Autonomous research agents.** Agents can now carry out the whole research loop and write a paper. In one evaluation, how well such papers matched their own files differed widely between agents {{cite:pf:S-003}}. Paperflow does not aim at autonomy. The person states the claim, approves the rule and answers for the verdict.

Paperflow does not claim any of these ideas as new. It tries to join them in one set of records that a person and a model share.

## ps-3

Paperflow has two parts {{cite:pf:S-001}}. A command-line tool keeps the records of a study in an agreed structure and checks their form. A set of Skills, which are written instructions, leads a language model and the person working with it through the research cycle. The tool does not build results and does not judge them.

The method rests on four principles.

- **Decide before you look.** The criterion for an answer is written down and frozen before the data is collected.
- **Every number leads back.** A number in a report points to a result, the result to its data and rules, and the question to its sources.
- **The tool checks form, people decide substance.** The tool checks structure, links and fingerprints. Questions, novelty, criteria and verdicts belong to a person.
- **Change is recorded, not hidden.** A changed frozen rule gets a new version and a reason. An abandoned record is retired and keeps its identifier.

## ps-4

## ps-5

## ps-6

This section gives reasons to expect an effect. None of them is a result of this paper.

**The order is in the records, not in the user's head.** The tool reads the records and reports the earliest tracked step that is not finished. A beginner does not need to know the order of a study in advance. They still need to understand the decision that each step asks of them.

**The criterion comes before the result.** A frozen rule leaves less room to choose a criterion after seeing the data. A plan alone does not ensure that people follow it {{cite:pf:S-005}}. Paperflow therefore keeps a fingerprint of the rule and reports a change.

**A check gives the model something definite to fix.** An instruction can be skipped without notice. A failed check names a file, a record and usually a field. In a narrower setting, a check on numbers worked when it ran without being asked {{cite:pf:S-006}}. A change of prompt can matter too. In one benchmark, removing pressure to finish made undisclosed fabrication much rarer, while models made up data as often as before {{cite:pf:S-009}}. The share of any effect that belongs to the check is an open question.

**A record gives a reader somewhere to look.** This helps only if the reader looks. In one user study, detailed provenance lowered trust but did not change how people edited the text {{cite:pf:S-008}}.

## ps-7

**No evaluation yet.** This paper describes a method. It does not show that the method works, for beginners or for anyone else. No study of the intended beginners has been carried out.

**Procedure, not skill.** A study can pass every check and still ask a poor question, use unsuitable data or analyse them wrongly. The tool does not rebuild a result from its data, so a wrong table with correct fingerprints passes. It compares a verdict with the tests of its decision rule, but this gives only a warning. A verdict of inconclusive is never compared, and a wrong rule is followed as readily as a good one.

**The checks are not a security barrier.** They catch missing links and unnoticed changes. They do not stop someone who sets out to get past them. A person or an agent can change data and seal it again, edit a record by hand, spell a number out in words, or mark a typed number as a literal. The Git history is then the remaining trace.

**Some safeguards are instructions only.** The Skills tell the model to stop and ask before it freezes a rule or records a verdict. The tool cannot tell whether it did. The name recorded for an act is declared, not authenticated.

**Cost of use.** The method adds records and steps. Whether beginners can carry this load, even with an assistant, is not known.

**Related ideas exist.** Tracing numbers in a paper back to data and code has been done before {{cite:pf:S-006}} {{cite:pf:S-007}}. This paper does not claim that idea as new.

**Future work.** Later studies will ask whether beginners can trace and rebuild more of their results with Paperflow, whether agents follow the process more consistently with it, and whether the executable check is the reason. The design of these studies is left open until the method is stable. This paper is itself kept with Paperflow. That is an illustration and not evidence.

## ps-3-1

A study is a folder of files, most of them small text records. Paperflow assumes that the user works inside a Git repository, so the history of the files is kept by Git. A study can be checked without Git, but then that history is missing. Every study has a team. Acts such as freezing a rule or recording a verdict are recorded under a team member, also when an agent did the work for that person. A model is not accepted as that member. Routine acts, such as linking, sealing or retiring a record, are not attributed.

## ps-3-2

A study is built from a small set of record types.

| Record | What it holds |
| --- | --- |
| Source | A reference, a stored copy if the user keeps one, and whether someone checked it |
| Hypothesis | A claim, the sources behind it, its decision rule and later its verdict |
| Innovation | What is new about a claim, the searches made, the closest work and a person's judgment of whether it has been done |
| Question | One part of a hypothesis that can be studied on its own |
| Dataset | The method of collection and a fingerprint of every data file |
| Rule | A versioned definition of how things are counted or compared |
| Product | A table, statistic or chart, what it was built from, and what it cannot show |
| Report section | Text whose numbers are references to cells of products |

The records link to each other.

```mermaid
flowchart LR
  S[Source] --> H[Hypothesis]
  S --> I[Innovation]
  I --> H
  H --> Q[Question]
  Q --> D[Dataset]
  D --> P[Product]
  R[Rule] --> P
  P --> V[Verdict]
  V --> T[Report]
  T --> A[Paper]
```

Because the links are recorded, the tool can trace a number back to its origin and list what a change would affect.

## ps-3-3

The Skills lead a study through eleven steps: state a hypothesis, register sources, establish what is new, split the hypothesis into questions, freeze the decision rule, collect data, build products, record a verdict, write the report, present it, and choose what to test next. The tool tracks seven of them, from the innovation to the report, and names the earliest one that is not finished for each hypothesis.

```mermaid
flowchart LR
  H[Hypothesis] --> S[Sources] --> I[Innovation] --> Q[Questions] --> F[Frozen rule] --> D[Data]
  D --> P[Products] --> V[Verdict] --> T[Report] --> O[Presentation] --> N[Next]
  N --> H
```

Establishing what is new means searching for existing work before the claim is researched {{cite:pf:S-001}}. The innovation record says what is new, where the search looked, what the closest work did and how the claim goes beyond it. A team member then judges whether it has already been done. The tool checks that the record is complete. It cannot tell whether the idea is new. Without an innovation judged not done, the tool refuses to freeze the decision rule for the first time. A member can go ahead anyway by giving a reason, for example for a replication, and a warning then stays. Science Superpowers also surveys prior work before its registration {{cite:pf:S-015}}. In Paperflow the survey is a record, and freezing the rule depends on it.

The person states or approves the claim. The split into questions is agreed with the person before the rule is written. Freezing the rule fixes which questions it covers, but not their wording or the data they need. A verdict can be supported, refuted, mixed, not supported, inconclusive or untested. A viewer can show the study in a web browser. Within each step the same loop runs: change one record, check the study, read the findings, and fix the errors.

## ps-3-4

The work is shared between three parties {{cite:pf:S-001}}.

| Party | Does | Does not |
| --- | --- | --- |
| Person | Chooses the question, judges whether the claim is new, approves the rule, decides what to do about warnings, answers for the verdict | Compute fingerprints or edit links by hand |
| Agent | Searches for existing work, registers sources, drafts records, collects data, builds results and writes, following the Skills | Loosen a record to pass a check |
| Tool | Gives out identifiers, edits links, freezes rules, computes fingerprints, checks, and warns when a verdict disagrees with its rule | Build results, judge or decide |

This split is what lets a user rely on a model for the work while the decisions stay with the user.

## ps-3-5

A finding is either an error or a warning. An error makes the check fail. A warning does not. It stays visible until the records change, and the tool has no way to mark it as accepted.

| The tool checks | The tool does not check |
| --- | --- |
| Links point to records that exist | Whether a link is meaningful |
| An innovation is complete and judged not done before a rule is first frozen, unless a member gives a reason | Whether the search was thorough or the idea is new |
| A passage quoted as the basis of a hypothesis is in the plain-text copy of its source, when there is one | Whether the passage supports the claim |
| A source marked as verified has a stored copy | Whether anyone really read it |
| Data and result files match their recorded fingerprints | Whether the data or the results are correct |
| A frozen rule is unchanged unless it has a new version and a reason | Whether the rule is a good one |
| It warns when a rule was frozen after a recorded collection date | Whether the recorded dates are true |
| Digits in report text sit in references, code or headings, and each cell reference exists | Whether the sentence says what the number means |
| A verdict names a team member and cites its evidence | Whether the evidence is good enough |
| It warns when a verdict disagrees with the tests of its frozen rule | Whether the rule tests the claim |

A product that was built from older data or an older rule is reported as stale.

## ps-3-6

Git and Paperflow keep different things. Git keeps the old contents of the files. Paperflow records what a change means.

- A frozen rule changes only with a higher version and an entry that gives the reason.
- A record is retired, not deleted, and its identifier is never used again.
- Before changing data or a rule, the user can ask what the change will reach.
- After the change, the products that no longer match are marked as stale.

Paperflow does not commit the daily work. The user or the agent does that with Git. The tool makes its own commit and tag when a version of a paper or a poster is frozen.

## ps-3-7

A paper is kept apart from the studies it draws on. It reads them and never changes them. It may draw on several studies. The tool warns about an active hypothesis that the paper neither includes nor leaves out. Leaving one out needs a reason, which the tool does not judge. A hypothesis without a verdict can only appear as a limitation or as future work. Numbers in the paper are again references to cells of products.

A version of the paper is frozen as a snapshot, which records what it used. Later changes are listed in a revision with their reasons, including answers to reviewers. Paperflow writes an index of the files for a separate typesetting tool and does not lay out the paper itself. On request it can also have language models review a snapshot. Their comments are recorded as AI reviews, to be answered like other review comments.
