# AGENTS.md

This repository generates and publishes the `ultralytics-platform` Python SDK and its `ul` CLI (Python>=3.11) from the Platform OpenAPI contract.

## Core Principles (CRITICAL)

**Less is more. The simplest solution is the best solution.** The action hierarchy for every change: **Delete > Replace > Add**.

1. **Solve at the owner**: Put behavior in the code path that owns or observes it. For fixes, never guard a symptom with a staleness check, initialization flag, skip-first-call branch, or `try/except` around broken logic; relocate the trigger and delete the wrong path. For features, extend the existing owner rather than creating a parallel abstraction.
2. **Search and reuse first**: Search the whole repository before creating a feature, component, helper, workflow, or utility. Reuse or adapt what exists, consolidate in-scope duplication in the shared owner, and delete duplicate paths. Three similar lines beat a helper nobody else calls.
3. **Delete and modify existing code before creating new code**: Bugfixes are net-negative by default unless deletion and relocation are demonstrably impossible. A new file must first prove it cannot fit cleanly in an existing owner.
4. **Keep scope minimal**: Implement only the simplest complete solution. Avoid impossible-state handling, speculative flags, compatibility shims, policy scaffolding, and unrelated cleanup. Tests are out of scope by default — rely on existing coverage and focused validation; only an uncovered, high-risk regression path justifies minimal new test code.
5. **Ship zero-regression, production-ready changes**: Understand what you remove instead of retaining broken code as insurance. Remove unused imports, functions, types, files, and comments; run relevant cleanup checks; and thoroughly debug and validate the changed owner. Do not break existing features or workflows unless the PR intentionally removes them with evidence.

**Review gate:** for every addition, the reviewer decides whether deleting or changing existing code would have fixed the problem instead — if it would, that is a blocking finding. A missing or thin PR description is never itself a finding.

NEVER push to `main`. NEVER force push. Always start work in a new git worktree (`git worktree add`) on a feature branch and open a PR — never edit the primary checkout directly, it may hold in-flight work.

## PR Workflow

After opening a PR:

1. Wait for the automated PR review and any header or spelling commits from Ultralytics Actions (`format.yml`), then pull and address every finding.
2. Review the full diff in-session against the Core Principles, performance, and the review gate above, then batch the fixes into one commit and push. After each round of bot or human commits, pull and resume the same reviewer on `<last-reviewed-sha>..HEAD` plus anything that delta could have invalidated. Repeat until the local head matches the live head.
3. Hand off or merge only on a clean final pass: one cold full-diff review returning LGTM with no findings, on a head that is still live at merge time.
4. Never fight other commits: Ultralytics Actions pushes header and spelling commits, and multiple users may work on the same PR. `git pull --rebase` before pushing; never reset or revert commits you did not author.
5. After the PR merges, clean up: remove local worktrees and branches for it, then `git checkout main && git pull`.

## Commands

```bash
uv venv --python 3.11 && source .venv/bin/activate
uv pip install pytest jsonschema referencing ultralytics -e ./sdk/python --torch-backend cpu
sha256sum --check openapi.sha256
if [ -d .generator ]; then git -C .generator switch main && git -C .generator pull --ff-only origin main; else git clone --branch main https://github.com/ultralytics/openapi.git .generator; fi
export OPENAPI_CONFIG="$PWD/openapi.config.json"
(cd .generator && bun install --frozen-lockfile && bun run generate)
diff --recursive --unified sdk/python .generator/generated/python # drift check; run before tests/builds
pytest tests -v
uvx ruff@0.16.2 format --check --line-length 120 sdk/python tests cli.py auth.py hooks.py
uvx ruff@0.16.2 check sdk/python tests cli.py auth.py hooks.py
```

CI (`.github/workflows/ci.yml`) tests Python 3.11 and 3.15 on Ubuntu against the generator's `main` branch; never pin a SHA or tag. After an intentional source change, regenerate and copy with `rsync --archive --delete .generator/generated/python/ sdk/python/`.

## Where to look

- CLI, credential discovery, response hooks → `cli.py`, `auth.py`, `hooks.py` (installed verbatim as `sdk/python/src/ultralytics_platform/cli.py`, `_auth.py`, `_hooks.py`).
- Generator config and package README source → `openapi.config.json`, `README.python.md` (becomes `sdk/python/README.md`).
- Pinned contract → `openapi.json`, `openapi.sha256`. Generated package → `sdk/python/`.
- Contract sync → `ci.yml` `Live` job (`Full API lifecycle`: `main` pushes, nightly, dispatch) replaces the snapshot, admin-merges an `automation/openapi-<hash>` PR, then runs the production canary `tests/live_readonly.py`.
- Releases → `.github/workflows/publish.yml`: publishes only after a fully green CI run on a `main` push (a red `Live` canary blocks it); the only bypass is a manual `workflow_dispatch` on `main` by `glenn-jocher`.

## Conventions

- **Version (CRITICAL):** the SDK package version MUST equal the upstream contract's `info.version` (`MAJOR.MINOR.PATCH`, no suffixes); CI asserts it. Never set `python.version` in `openapi.config.json`, bump the SDK independently, edit versions in generated files, or restore `max(API, SDK)` logic. SDK-only fixes merge as source changes, then ship when the Platform API maintainers bump and deploy the contract. If the SDK was published ahead of the API, the API must advance past every published SDK version; never downgrade or reuse a version.
- Never hand-edit `openapi.json` (including `x-codeSamples`) or anything under `sdk/python/`; a PR that changes `cli.py`, `auth.py`, `hooks.py`, `README.python.md`, or `openapi.config.json` must include the regenerated `sdk/python/` copies or the drift check fails.
- Keep public docs and PR text scoped to the public upstream contract: no private repository names, internal paths, or private PR links.
- `format.yml` sets `python: false` and `prettier: false`; run `uvx ruff@0.16.2 format --line-length 120 cli.py auth.py hooks.py tests` yourself. Ultralytics Actions adds license headers to hand-written files; generated files get theirs from `header` in `openapi.config.json`.
- Keep the Validation sections of `README.md` and `README.zh-CN.md` aligned with `ci.yml`.

## Pitfalls

- `tests/live_readonly.py` is not read-only and not collected by pytest: it needs `ULTRALYTICS_API_KEY`, runs against production, and creates and deletes `sdk-ci-*` resources. Operations that cannot succeed on the canary account are wrapped in `expected_error(...)` (403s listed in `EXPECTED_FORBIDDEN`); the final gate fails if that error-only set drifts.
- `ULTRALYTICS_API_KEY=""` does not disable auth: `_resolve_api_key` falls through to the saved `yolo login` key (`tests/test_cli.py` relies on this). Only `Platform(api_key="")` disables the header.
- `ul` inputs: `@-` (stdin) may feed at most one argument per invocation; binary fields must be `@path`, even inside a multipart `body` JSON.
- `ul login`/`logout` and local commands run through the `ultralytics` entrypoint and require it; `ul cloud <resource>` commands do not.
