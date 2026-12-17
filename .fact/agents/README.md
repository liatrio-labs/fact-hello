# fact-hello factory

This directory defines the 3-stage zero-workflow, zero-broker software factory for `liatrio-labs/fact-hello` using `events.provider: cursor-automations`.

- `_factory.md`: project tool, `cursor-automations` event provider, Grok Build `cursor` profile, and factory limits.
- `spec.md`: Stage 1 (intake on `factory`) — writes a technical spec comment and applies `fact:stage:implement`.
- `implement.md`: Stage 2 (triggered by `fact:stage:implement`) — implements the spec with tests, opens a PR (`Closes #<issue>`), and applies `fact:stage:review`.
- `review.md`: Stage 3 (triggered by `fact:stage:review`) — verifies the PR, addresses review comments / requested changes, and comments when checks pass and the PR is approved and ready to merge.

## Commands

```bash
fact login
fact validate --strict
fact graph
fact plan
fact apply
```
