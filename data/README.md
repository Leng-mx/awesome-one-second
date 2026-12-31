[Awesome One Second](../README.md#fields) / [Contributing](../CONTRIBUTING.md)

# Data dictionary

[projects.json](projects.json) is the canonical list. [projects.csv](projects.csv) is a generated UTF-8 export with a byte order mark. Import IDs as text to retain leading zeros. Numeric durations in the project list are in milliseconds.

| Field | Definition |
|:---|:---|
| `id` | Stable key for links and local bookmarks. December 2026 arXiv entries retain five-digit IDs. Later entries use `YYMM-NNNNN`. Other projects use a lowercase slug. |
| `name` · `task` | Display name and a short description of the output. |
| `date` · `updated` · `added` | First release, optional amendment, intake date. Omitted intake dates belong to the initial batch on 2026-12-30. Dates are UTC, YYYY-MM-DD. |
| `field` | Key from [fields.json](fields.json). The field definition supplies the display name, navigation group and description. Optional `previous_field` keeps a legacy category link reachable after a move. |
| `topic` | Activity key from [topics.json](topics.json). Several projects can share a topic. |
| `route` | Primary acceleration technique in the [method index](../docs/methods.md). |
| `scope` | `Task`, `Step`, `First output`, `Stage` or `Amortized`. See [timing definitions](../docs/method.md#clock). |
| `timing` · `ms` · `lower_ms` | `Reported`, `Approximate`, `Upper bound`, `Estimate`, `Budget`, `Amortized` or `Range`. A range stores its upper end in `ms` and its lower end in `lower_ms`. |
| `baseline` · `before_ms` | Named comparison and numeric time. Use null for missing comparable times. |
| `baseline_timing` · `before_max_ms` | Optional `Approximate`, `Budget` or `Range` qualifier. A range stores its lower end in `before_ms`. |
| `setup` · `method` · `caveat` · `note` | Timing conditions, acceleration technique, limits and optional comparison note. |
| `source` | `type` is `Paper`, `Repository` or `Article`. Include `title`, `url`, `evidence` and a readable `location`. |
| `resource` | Optional additional repository, model or project page. |
| CSV extras | `field` and `topic` expand to names. `papers` gives the frozen topic count when available. `reading` and `before_reading` are formatted values. Source fields are flattened. |

## Film chapters

[film.json](film.json) maps the [film](../docs/film.md) to project IDs in the December 2026 edition. Times are in **seconds** from the start of the film. The chapter menu plays from `start` so the viewer can follow the dot. A `#film=PROJECT_ID` link pauses on the result at `at`. The final three sections start at `outro`, `reflection` and `question`. Their links use `#film=overview`, `#film=reflection` and `#film=question`.

[film-comparisons.csv](film-comparisons.csv) contains one row per dot in the overview, ordered from top to bottom and left to right. Both times must be directly reported. `sample` records the catalog size, the number of eligible pairs and the counts at or below 1,000 ms for each method. Later additions to the catalog leave this edition unchanged.

## Topic activity

[edition.json](edition.json) stores review dates and snapshot metadata. [matches.csv](matches.csv) has one row per matched arXiv ID with space-separated topic keys. Topics can overlap. A new topic may provide independent `evidence` and a short `signal` instead of a historical paper count. See [methodology](../docs/method.md#interest).

## Reproduction data

| File | Unit |
|:---|:---|
| [span.csv](lab/span.csv) | Scene, selected camera counts and three run times in **seconds** |
| [pen-default.csv](lab/pen-default.csv) | One seed across the nominal, thick and adjusted policy conditions |
| [pen-extended.csv](lab/pen-extended.csv) | One seed across the two thick-pen conditions |

`nominal` means the original grip on a 16 mm pen. `thick` and `adjusted` use a 17.6 mm pen. Each condition stores net turns and a binary pass flag. See [reproduction instructions](../docs/lab.md).
