# Research repository guidance

- Scope: quantify the influence of the amount and position of controlled iris occlusion on ocular identification and false correspondences. Do not infer a universal anatomical minimum or a causal disease effect from this protocol.
- Run scientific modules through `python scripts/run.py MODULE`; data and result paths resolve from the repository root. Source modules are in `src/`, tests in `tests/`.
- Preserve original experimental records, counts, thresholds, model identifiers and source hashes in `results/`. Dated source snapshots are evidence, not the current execution entry points.
- Never overwrite a completed run. Register a new output directory, environment and provenance for a new experiment. Do not recalibrate on test results.
- For new SAM experiments, prefer the latest compatible official SAM 3 release; verify source/checkpoint revisions and hardware compatibility. Use a separate environment and preserve the environment of every active or completed comparison.
- Keep raw images, participant identifiers, scores per image, weights, caches, credentials and local machine state out of version control. Dataset and model licenses remain distinct from code licensing.
- Preserve numerical results when editing historical research logs. Remove meeting scripts, administrative schedules and unrelated demonstration material from the publication tree.
- Validate Python syntax, local documentation links, aggregate result consistency and relevant synthetic unit tests after code or path changes. Do not claim a new inference or independent replication from such checks.
