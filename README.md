# fact-hello

A clean, **zero-workflow / zero-broker** demo repository for [`fact`](https://github.com/liatrio-labs/fact) defining a 3-stage software factory powered by Grok Build cloud agents (`events.provider: cursor-automations`).

There are **no** `.github/workflows/fact-*.yml` files, **no** `fact-broker` service, and **no** Cursor/Grok API keys stored as repository secrets. `fact apply` provisions the GitHub labels, keeps `.github/ISSUE_TEMPLATE/fact-task.yml` in sync, and registers team-scoped Grok Build automations directly via `AutomationsService`.

## 3-Stage Factory Flow

| Stage | File | Trigger Label | What the Cloud Agent Does |
| --- | --- | --- | --- |
| **1. `spec`** | `.fact/agents/spec.md` | `factory` (applied by issue template) | Reads the issue + repo context, posts a structured technical spec (problem statement, proposed changes, acceptance criteria, test plan), and applies `fact:stage:implement`. |
| **2. `implement`** | `.fact/agents/implement.md` | `fact:stage:implement` | Implements the spec on a new branch with unit tests, runs the test suite, opens a PR (`Closes #<issue>`), links the PR on the issue, and applies `fact:stage:review`. |
| **3. `review`** | `.fact/agents/review.md` | `fact:stage:review` | Verifies the PR against the spec, addresses requested changes or inline review comments with follow-up commits and replies, and comments once checks pass and the PR is approved and ready to merge. A human always merges. |

> **Note on Stage 3 PR review triggers:** As of [`liatrio-labs/fact#101`](https://github.com/liatrio-labs/fact/pull/101), `fact`'s `cursor-automations` provider configures `GitLabelEvent` (`issues: true`, `onAdded: true`) for each stage and does not yet wire native GitHub PR review event triggers (`pull_request_review.submitted` / `pull_request_review_comment.created`). Stage 3 therefore triggers via the `fact:stage:review` label on the issue; re-applying `fact:stage:review` after leaving PR review comments will re-run Stage 3 until native PR review triggers are added to `fact`.

## Demo Walkthrough

### Prerequisites

- The Cursor / Grok Build GitHub App is installed on `liatrio-labs/fact-hello`.
- You are authenticated with GitHub (`gh auth login` or `GH_TOKEN`).
- You have the `fact` CLI built from `liatrio-labs/fact` (with `cursor-automations` support from PR #101).

### 1. Sign in to Grok Build / Cursor

```bash
fact login
# Headless / SSH:
fact login --no-browser
```

### 2. Validate and inspect the factory graph

```bash
fact validate --strict
fact graph
```

### 3. Preview and apply the factory

```bash
fact plan
fact apply
```

`fact apply` creates the required GitHub labels (`factory`, `fact:stage:spec`, `fact:stage:implement`, `fact:stage:review`, status labels), verifies `.github/ISSUE_TEMPLATE/fact-task.yml`, and creates the 3 team-scoped automations in Grok Build. Re-running `fact apply` reports zero changes.

### 4. Trigger a live run from GitHub Issues

1. Open **Issues → New issue** in `liatrio-labs/fact-hello` and choose **fact-hello task**.
2. Describe a small, self-contained change (for example: *"Add a `--shout` CLI flag to `hello.py` that uppercases the greeting, with tests."*).
3. Submit the issue. GitHub automatically applies the `factory` label.
4. Watch the 3 stages run:
   - **Stage 1 (`spec`)** posts a structured spec comment and adds `fact:stage:implement`.
   - **Stage 2 (`implement`)** opens a Pull Request with code + tests (`Closes #<issue>`) and adds `fact:stage:review`.
   - **Stage 3 (`review`)** verifies the PR, addresses any review feedback, and reports when the PR is ready to merge.

## Running the Demo App Locally

Zero external dependencies — runs with standard Python 3:

```bash
python3 hello.py              # Hello, world!
python3 hello.py Casey        # Hello, Casey!
python3 -m unittest -v        # run the test suite (also works with pytest -q)
```
