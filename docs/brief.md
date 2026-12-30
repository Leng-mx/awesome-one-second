[Awesome One Second](../README.md) / [Contributing](../CONTRIBUTING.md)

# Monday review

[Standing task #1](https://github.com/Leng-mx/awesome-one-second/issues/1) · Every Monday, UTC · Manual review

## Discovery

1. Run `python3 tools/intake.py` to print the review window, arXiv searches, GitHub searches and open submissions.
2. Check original project releases and technical blogs. Review the full 30-day window to catch indexing delays. Prioritize work released since the last accepted batch.
3. Look beyond the existing categories. Keep work that delivers a concrete output in milliseconds or a few seconds and has an active use case. Check that a model upgrade or second paper has a distinct contribution.

## Verification

- [ ] Check first release date, original URL and a direct benchmark locator.
- [ ] Record the old and new times, units, timing scope, inputs, hardware, warmup and quality changes.
- [ ] Confirm relevance with a topic or a public adoption or benchmark signal.
- [ ] Search for duplicates by name, source, paper ID and repository.
- [ ] Reuse the closest fitting category. Add a category when the task falls outside the current taxonomy.
- [ ] Keep questionable results out of the count. Do not promote a preprint, screenshot or speedup factor without a traceable time.

## Publication

Use the [batch format](../CONTRIBUTING.md#batch). The preview checks the entire proposed catalog. The apply command updates local data, generates the public list and builds the offline site.

~~~sh
python3 tools/intake.py ../batch.json
python3 tools/intake.py ../batch.json --apply
python3 tools/build.py --check
python3 tools/lab.py
python3 -m unittest discover -s tests
git diff --stat
~~~

Review the new links, filters, export and category pages before publishing. Check the public commit and Pages copy after pushing. If no candidates qualify, leave the catalog unchanged.
