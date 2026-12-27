# AI Workflow

holodesk is built with the same division of labour as
[DevLens](https://github.com/JoaoAlves20/DevLens):

| Role                     | Who                                 | Responsibilities                                                                          |
| ------------------------ | ----------------------------------- | ----------------------------------------------------------------------------------------- |
| **Owner / orchestrator** | João Alves                          | Vision, scope, every decision, building and testing the hardware, approval of every merge |
| **Implementer**          | Claude (Anthropic), via Claude Code | Code, tests and documentation; options and trade-offs; commits, pushes and pull requests  |

## Rules

1. **The AI never decides silently.** Choices that affect the product or the architecture are
   presented with a recommendation. Anything the AI had to propose while implementing is marked
   "Proposed" in [DECISIONS.md](DECISIONS.md) until the owner approves the PR.
2. **Nothing reaches `main` without approval.** Work happens on a branch, CI must be green, and the
   AI squash-merges only after the owner explicitly approves.
3. **Every Day leaves the documentation true:** `CHANGELOG.md`, `DECISIONS.md`, `ROADMAP.md` and
   both READMEs.
4. **What was not tested on real hardware is said so.**

## Session loop

1. The owner opens "Day N".
2. The AI presents the decisions of the day; the owner decides.
3. The AI implements, tests and opens a PR.
4. The owner tries it and says "approved"; the AI merges.
