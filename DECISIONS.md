# Decision Log

Product and architecture decisions belong to the project owner (**João Alves**). The AI (Claude)
presents options, trade-offs and a recommendation; the owner decides. See
[AI_WORKFLOW.md](AI_WORKFLOW.md).

| ID    | Date       | Decision                   | Chosen                                                                                                                                 | Alternatives considered                                              | Status                   |
| ----- | ---------- | -------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- | ------------------------ |
| D-001 | 2026-12-27 | Project name               | `holodesk`                                                                                                                             | `holograma`; `stark-table`                                           | Decided                  |
| D-002 | 2026-12-27 | Repository visibility      | Public                                                                                                                                 | Private                                                              | Decided                  |
| D-003 | 2026-12-27 | Technology                 | React + TypeScript + Three.js (React Three Fiber, Vite)                                                                                | Plain Three.js; Unity                                                | Decided                  |
| D-004 | 2026-12-27 | Look of the objects        | Blue hologram on pure black; black also becomes transparent on a reflective pane                                                       | Realistic; both with a switch                                        | Decided                  |
| D-005 | 2026-12-27 | How the hand is read       | Two gloves with sensors first; reading the bare hand comes later                                                                       | Bare hand by camera from the start                                   | Decided                  |
| D-006 | 2026-12-27 | Order of work              | On screen → mouse → hand → voice, one step per Day, same process as DevLens                                                            | —                                                                    | Decided                  |
| D-007 | 2026-12-27 | How an object is described | Plain data: named parts made of simple shapes, never executable code. Files (Day 6) and Claude (Day 7) can then produce objects safely | A component per object; ready-made GLB files                         | Proposed in the Day 1 PR |
| D-008 | 2026-12-27 | Glove hardware, version 1  | ESP32-C3 Super Mini powered by 3 AAA batteries                                                                                         | Seeed XIAO (out of stock); lithium battery (needs a matched charger) | Proposed in the Day 1 PR |
| D-009 | 2026-12-27 | Languages                  | Code and docs in English, interface and glove manual in Portuguese, README in both                                                     | Everything in one language                                           | Proposed in the Day 1 PR |

## Open questions

- **Day 7, how the page talks to Claude.** The owner wants to use the regular Claude plan, not a
  separately billed API key. To be checked and decided at the start of that Day.
