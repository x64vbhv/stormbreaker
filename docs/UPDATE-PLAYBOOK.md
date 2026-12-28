# Update playbook

Every benchmark or skill update, check all of these before upload:

1. SKILL.md: rule or lesson integrated, both copies synced, frontmatter ok.
2. BENCHMARKS.md: new row with result, denominator, valid/invalid split, control, limit beside number. Old rows superseded are labeled, not silently kept as current.
3. README.md: benchmark table row, chart alt text, status and FAQ claims match BENCHMARKS.
4. assets/benchmark.png: regenerate best first, failing last, green pass amber partial red fail/not-run, limit beside every number, compress lossless, show before upload.
5. CHANGELOG.md: date-based entry, no version framing until stable release.
6. docs/CLAIMS.md and docs/COMPETITORS.md: new claims and competitor data dated and sourced, no internal paths or tactics.
7. references/field-notes.md and benchmark-history.md: dated detail there, not in SKILL core.
8. Grep sweep: removed claims, stale numbers, personal names, internal paths, bare aggregates.
9. Verify: frontmatter, evals sanity with mutant failing, install clean HOME, local links and nav anchors, external badge URLs.
10. Upload batch via Mac Chrome website, descriptive commit title matching action, verify live render. Delete unused files in same batch.
