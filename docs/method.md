[Awesome One Second](../README.md#fields) / [Contributing](../CONTRIBUTING.md)

# Selection criteria

| Requirement | Policy |
|:---|:---|
| Recency | First public release within 30 calendar days of intake, inclusive, in UTC. The initial batch covers 1–30 December 2026. Older entries stay in the [archive](recent.md). |
| Scope | A concrete result delivered in milliseconds or a few seconds. Prefer a substantial reduction from seconds or minutes. An improvement within one second should matter to an interactive application. |
| Relevance | An active research topic, a widely used benchmark or a documented production workload. Include an independent signal of demand for a new topic. |
| Evidence | Link to an author-reported table, figure, PDF page, article section or benchmark pinned to a commit. Record the input, hardware, timing boundary and quality trade-off. |
| Identity | One entry per method. Combine papers, code, demos, model sizes, hardware configurations and dataset results from the same release. |
| Exclusions | Throughput alone, reciprocal FPS, simulated time spans, speedup factors without a time, unsupported claims and duplicate releases. [Open problems](ideas.md) are separate. |

For arXiv, use the [v1 submission date](https://info.arxiv.org/help/api/user-manual.html) and link the first version. A newer paper in an established repository qualifies if the method is new. For standalone repositories, verify a dated public benchmark. The initial batch uses repository creation dates alongside benchmark commits. GitHub creation time alone cannot establish when a private repository became public. Articles use their original publication date with later amendments listed separately.

<a id="clock"></a>

## Timing definitions

| Tag | Measurement | Typical exclusion |
|:---|:---|:---|
| No tag / Task | Complete output from the stated inputs | Work needed to obtain those inputs, such as camera poses |
| Step | One decision, control update or frame response | Remaining episode or sequence |
| First output | First token, audio packet or spoken response | Completed answer or recording |
| Stage | A named component of a longer pipeline | Other components, transfer or display |
| Amortized | Author-reported average cost per item in a batch or worker pool | Single-request latency |

- **Baseline → Result** uses a representative comparison from the source. Hardware, batch size, precision and quality may differ. Click a project name for the exact conditions.
- **Single time** indicates no defensible numeric baseline for that workload. The benchmark record still names the alternative.
- **≈**, **<**, **est.** and **budget** indicate approximate values, upper bounds, component estimates and fixed time budgets. Filters use the upper end of a result range and the lower end of a baseline range.
- [Subsecond tasks](crossing.md) require a complete task with baseline over 1 s and reported result at most 1 s. Fixed budgets and component estimates are excluded. A warm-start or precomputed-input assumption can still apply.

<a id="interest"></a>

## Topic activity

[Topic counts](topics.md) · [Queries](../data/topics.json) · [Matching paper IDs](../data/matches.csv) · [Counting script](../tools/activity.py)

The 30 December 2026 [arXiv OAI-PMH](https://info.arxiv.org/help/oa/index.html) snapshot contains **45,326** unique records with a `2612.` identifier and a metadata creation date of 1–30 December. The 61 queries matched **10,196** distinct records. This is a frozen sample. Indexing delays and later revisions can change live results.

Each query matches whole words in the title or abstract after NFKC normalization, case folding and replacement of punctuation with spaces. Each paper counts at most once per topic. Topics overlap. Broad keywords can match background references or miss synonyms. Counts measure research activity and cannot establish product adoption, speed or review quality.

New topics outside the snapshot use an explicit evidence link. Only topics with a matching snapshot query receive paper counts. To verify the original sample against local metadata, run `python3 tools/activity.py snapshot.jsonl` with the fields `id`, `created`, `title` and `abstract`.

## Verification

Most sources are preprints. Timings belong to the authors unless marked otherwise. [Independent checks](lab.md) cover a reanalysis of 165 SpanSfM runs and 2,432 pen-spinning simulations. The grip-rewrite time comes from the original blog.
