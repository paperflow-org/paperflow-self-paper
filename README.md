# Paperflow self paper

A paper about [Paperflow](https://github.com/paperflow-org/paperflow), built in the open with Paperflow itself.

## Layout

The repository root is a Paperflow study about Paperflow; `papers/paperflow/` is the paper that draws on it. The paper is not aimed at a specific venue. The current work is the description of the method; experiments are left for later. No data has been collected and no verdict is recorded. Ideas for later studies are in [notes/study-design.md](notes/study-design.md).

```sh
paperflow validate
paperflow paper validate papers/paperflow
```

- `STUDY.yaml`, `TEAM.yaml`, `PLAN.yaml`: the study, its team, and who holds each hypothesis.
- `hypotheses/` (H-001 to H-008), `innovations/` (I-001 to I-005), `notes/` (study ideas, a probe script and the harness of a pilot, whose runs are not study data), `products/` (declared lineage only).
- `data/`: empty, since no data has been collected.
- `sources/` (S-001 to S-045): one folder per source with a `source.yaml`. A copy is stored only where its licence allows it; otherwise the source is link-only.
- `papers/paperflow/`: the paper. `presentation/`: presentation text and report. `rules/`: empty.
- `Dockerfile`, `.dockerignore`: a static site of the study, built with Paperflow Viewer and served by nginx: `docker build -t study-site . && docker run --rm -p 8080:80 study-site`. The default viewer image exists only on the deployment machine; elsewhere pass `--build-arg VIEWER_IMAGE=<a Paperflow Viewer image>`. The build copies the working tree (except what `.dockerignore` lists), so build from a committed state.

## License

Copyright 2026 NEU DataSpark. This work is licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). Third-party files under `sources/` keep their own licenses, listed in each `source.yaml`.
