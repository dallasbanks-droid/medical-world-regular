# Solver / reviewer isolation contract (allowlist v1.0)

## What the solver sees
Exactly: the task prompt, `/workdir/evidence` (the shared drive, read-only), empty `/workdir/templates` (read-only),
`/workdir/deliverable` and `/workdir/scratch` (writable), and the seven runtime tools (`bash, read, write, edit, list_dir, create_dir, search`).
The machine-readable form is `release/solver_allowlist.json` (versioned; it pins the drive by file count and a SHA-256 over every path+hash).

## What the solver must never see
Everything else in this package: `tasks/` (rubric, gold answer, evidence key, walkthrough, grader, fixtures), `gym_package/task_data/meridian/worlds` and
`solutions` (reward declarations and gold memos, host-side by gym design), `release/`, `validation/`, `docs/`, and the authoring tree.
Run models only through the gym; never with this package or the repository mounted or in view.

## Tests
- `release/check_isolation.py` (stdlib, runs from a clean unpack): builds the mount from the allowlist; every drive file readable and hash-pinned; no reviewer file present by name or hash; no reviewer marker and no copied gold passage in any drive text.
- `validation/solver_session_transcript.md`: scripted session through the gym's own file tools: permitted calls succeed, reviewer files are unreachable by absolute path, traversal, symlink and search.

## Not demonstrated
Container isolation for `bash` (uid jail, no network, no host mounts) is enforced by the gym's Docker image; it needs a run through the real gym and has
not been demonstrated. No live model session was run. Until both are done, isolation is demonstrated for the file tools and the mount content only.
