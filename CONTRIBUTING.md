[Awesome One Second](README.md#fields) / [Selection criteria](docs/method.md) / [Monday review](docs/brief.md)

# Contributing

[Suggest a project](https://github.com/Leng-mx/awesome-one-second/issues/new?template=project.yml) or submit a pull request. Include the first public release date, original benchmark URL, timed output, hardware, baseline, result and any change in quality.

- Use English and one entry per method. Link the paper and implementation together.
- Prefer a benchmark table, pinned commit, figure or PDF page over a promotional claim.
- Clearly distinguish whole tasks, steps, first output, pipeline stages and amortized costs.
- Contribute original short descriptions. Keep third-party PDFs, model weights, credentials and local environments out of this repository.

<a id="batch"></a>

## Add projects

1. Run `python3 tools/intake.py` for the current 30-day window and source searches.
2. Put verified records in a JSON array outside the checkout, for example `../batch.json`. Follow the [data dictionary](data/README.md) and the [existing records](data/projects.json).
3. Use the existing `field` and `topic` keys when they fit. For a new category, supply the inline definition below on its first entry. Later entries in the same batch can use its key.
4. Preview before writing. The importer uses UTC and preserves previously accepted records. Use `--as-of YYYY-MM-DD` to preview a specific review date.

~~~sh
python3 tools/intake.py ../batch.json
python3 tools/intake.py ../batch.json --apply
python3 tools/build.py --check
python3 tools/lab.py
python3 -m unittest discover -s tests
~~~

For an overlapping search window, add `--skip-known` to both intake commands. The importer prints each match and keeps the first record. It matches paper versions, repository aliases, implementation links and normalized method names. A conflicting source for the same ID or an out-of-window new release still stops the import. An empty or fully duplicated batch leaves all files and review dates unchanged.

### New category

Example of the `field` value for a new domain. The importer can derive the key from the label. An explicit key keeps URLs stable. A previously unseen group gets its own navigation row.

~~~json
{
  "key": "geospatial",
  "label": "Geospatial Analysis",
  "group": "Science",
  "description": "Map processing, spatial joins and geospatial indexing"
}
~~~

A new topic outside the original snapshot uses an inline `topic` object with `label`, a brief `signal` of task relevance and an HTTPS `evidence` URL. Supply `key` if the derived key would be ambiguous. Never invent a paper count. A new category may reuse an existing topic.

## Correct existing projects

Edit [projects.json](data/projects.json) in place and preserve stable IDs. Run `python3 tools/build.py` and review the diff. This regenerates the README, categories, indexes, CSV, SVGs and offline HTML. The [web source](web) and [build script](tools/build.py) contain the layout.

Python 3.10+ and the standard library are sufficient for the build and tests. Open `index.html` in a browser to verify search, filters, saved projects and CSV export. The [lab instructions](docs/lab.md) list optional dependencies for rerunning upstream simulations.
