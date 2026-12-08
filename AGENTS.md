## Git conventions

- Never push to the remote `main` branch.
- Name ticket branches `prefix/[id]-[short-name]` (e.g. `feat/10-quasar-vitest`) and use the same prefix in commit messages (e.g. `feat: set up Quasar Vitest`). Other prefixes can be fix, chore, docs, ci, etc
- Create new ticket branches from `origin/main` unless another base is specified. Always use `--no-track` so the base branch does not become the upstream. For example, run `git switch --no-track -c feat/10-quasar-vitest origin/main`.
- Verify with `git branch -vv` that the new branch has no upstream. When publishing it, explicitly target the matching remote ticket branch and set that branch as the upstream. For example, run `git push --set-upstream origin feat/10-quasar-vitest:refs/heads/feat/10-quasar-vitest`.

