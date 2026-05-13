# extension_benchmark

Hand-labeled benchmark fixtures for [recost-dev/extension](https://github.com/recost-dev/extension)'s scanner accuracy gate. The gate code (`runner.ts`, `metrics.ts`, `baseline.json`) lives in `extension`; this repo holds the corpus.

`extension` pins one commit of this repo via its `.benchmark-fixtures-sha` file and clones it during CI to measure detection precision / recall.

## Layout

Each fixture is a top-level directory:

```
<slug>/
  src/                # vendored source from an upstream OSS repo (10–50 files)
  expected.json       # ground-truth annotations — see schema in extension/benchmark/schema.ts
  FIXTURE.md          # provenance: source URL, commit SHA, license, scope
```

## Adding a fixture

1. Branch from `main` as `fixture/<slug>`.
2. Vendor a 10–50 file subset of a permissive-licensed (MIT / Apache-2.0 / BSD) upstream OSS repo into `<slug>/src/`. Preserve any upstream license notices.
3. Write `<slug>/FIXTURE.md` with the upstream URL, commit SHA, license, and a 2–3 sentence scope statement.
4. Hand-annotate `<slug>/expected.json` against the schema in `extension/benchmark/schema.ts` (`schemaVersion: 1`). Paths in `expected.json` are relative to the fixture root (e.g. `src/foo.ts`).
5. Open a PR to this repo. Each fixture is reviewed individually.
6. After merge, bump `.benchmark-fixtures-sha` in `extension` to pick up the new fixture in the gate.

## License policy

Only MIT / Apache-2.0 / BSD upstream sources. Reject GPL, AGPL, or unclear-licensed code. Upstream `LICENSE` files are preserved alongside vendored source where present.
