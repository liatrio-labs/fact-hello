---
version: 1
name: fact-hello

project-tool:
  provider: github-issues
  intake:
    label: factory
    require-permission: triage
  stage-marker: label
  comments:
    include-from: collaborators

repository:
  provider: github
  repo: liatrio-labs/fact-hello

events:
  provider: cursor-automations

profiles:
  cursor:
    provider: cursor
    model: composer-2

defaults:
  limits: { timeout: 30m, cooldown: 1m }

limits:
  max-items-in-flight: 3
  max-runs-per-item: 10
  max-runs-per-day: 50
  budget-per-day: 100usd
---
The fact-hello software factory. Open an issue with the **fact-hello task** template (which applies the `factory` label) to start it.

1. `spec` writes a concrete technical specification on the issue and applies `fact:stage:implement`.
2. `implement` implements the spec with tests, opens a Pull Request (`Closes #<issue>`), and applies `fact:stage:review`.
3. `review` monitors the Pull Request for review comments, requested changes, and approvals, pushing follow-up fixes or commenting when ready to merge. A person always merges.
