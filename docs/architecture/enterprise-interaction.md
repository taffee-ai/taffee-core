# How an enterprise interacts with Taffee

Status: design, agreed in conversation on 2026-10-17. Nothing here is built. This is the first thing a new enterprise user should understand, and it governs how every pillar is designed.

## The one flow

Every request starts the same way. An external entity sends an **intent record**, saying what it wants to do. The entity can be an IDE prompt, another agent, or a UI or CLI.

An intent record carries: the objective, the requester's identity, the data class, the risk class, and any constraints.

The orchestrator searches for parts and returns the parts and the gaps to the entity. The entity decides whether to draft the missing agent with its own LLM or ask the platform for a draft. Every draft is checked and promoted the same way. Those are the only two outcomes.

## The sequence

The entity decides where the draft comes from. The orchestrator returns the parts and the gaps to the entity. If the entity has its own LLM, it drafts internally. If not, it asks the platform for a draft. Either way, the draft comes back to the orchestrator for the same verification.

```
Entity        Entity LLM    Orchestrator    Registry    Platform LLM   Verification   Govsec
  │ intent ────────────────────►│               │             │              │           │
  │                             │ search parts ►│             │              │           │
  │                             │◄ parts, gaps ─│             │              │           │
  │◄── parts and gaps ──────────│               │             │              │           │
  │                             │               │             │              │           │
  │ ── if entity has its own LLM ──────────────────────────────────────────────────────── │
  │ draft gaps ►│               │             │              │           │
  │◄ draft ─────│               │             │              │           │
  │ submit draft ──────────────►│             │              │           │
  │                             │               │             │              │           │
  │ ── else (no LLM) ──────────────────────────────────────────────────────────────── │
  │ request platform draft ────►│               │             │              │           │
  │                             │ draft request ───────────►│              │           │
  │                             │◄ draft (manifest, code, scenarios) ─────│           │
  │                             │               │             │              │           │
  │                             │ check draft ────────────────────────────────────►│
  │                             │◄ tests, labels, sanitisation result ───────────│
  │                             │ promotion decision (risk class) ───────────────────────────►│
  │                             │◄ allow / owner review ─────────────────────────────────────│
  │◄── status: available or pending ───────────│               │             │           │
```

The entity makes the choice. The platform never decides for it, and the platform's own LLM is used only when the entity asks for it. Whichever LLM drafts, the draft goes to the orchestrator and is verified in the same way.

## What a draft is

Whoever writes the draft, it has the same three parts:

1. **A manifest** for the new agent, in the catalog format, with its outcomes, tools, roles and limits.
2. **Code** for any new tool the draft needs. New tools are quarantined until admitted (T-002).
3. **Scenarios** that check each outcome. The intent's requester reviews them.

## The rule that makes this safe

The check does not depend on where the LLM runs. A draft from the entity's LLM and a draft from the platform's LLM pass through the same verification, the same sanitisation, and the same promotion decision. An entity's own LLM gets no shortcut, and the platform's LLM gets no extra trust.

## Promotion

Promotion depends on the risk class in the intent record, set by policy in govsec:

- **Low risk** (read-only, narrow scope): promoted automatically once every check passes.
- **Higher risk** (writes to a system, spends money, touches restricted data): a named owner approves, with the scope recorded.

Until promotion, the draft runs only in the sandbox, with no platform tools and no side effects.

## What the entity sees

`submitted → drafted → verified → available`, or `pending owner review`, with the evidence for each step attached. The same status appears whether the LLM was the entity's or the platform's.

## Pillar responsibilities

| Pillar | Responsibility in this flow |
|---|---|
| Orchestrator | Receives intent, plans, asks for drafts, runs verification, spins up promoted agents |
| Capabilities | Registry search, admission of new tools, the validators and labels, the catalog |
| Govsec | Risk classes, promotion policy, sanitisation and injection rules, grants |
| Evaluation | Scenario checks and trial runs |
| Model router | Serves the platform LLM in Case 2 (outside this pillar) |

## Gap to implement

Every item below is missing today. Items are grouped by the repository that owns them. IDs are in the umbrella roadmap (EI-nn).

| ID | Owner | Item | Depends on |
|---|---|---|---|
| EI-01 | umbrella (contracts) | Intent record schema: requester identity, objective, data class, risk class, constraints, entity kind | none |
| EI-02 | umbrella (contracts) | Draft contract schema: manifest, code, scenarios, and the status events the entity receives | EI-01 |
| EI-03 | capabilities | Draft validation: manifest schema, new-tool code through quarantine (T-002), composition check (S-016) | EI-02, S-002 |
| EI-04 | capabilities | Gap detection: search the registry for parts that match the objective (S-017, extends S-008) | S-008 |
| EI-05 | capabilities | Composition of existing parts into a new agent manifest (A-009) | EI-04, A-001 |
| EI-06 | evaluation | Scenario generation from the intent, with requester review (E-001) | EI-01 |
| EI-07 | evaluation | Trial runner for drafts, with the same checkers as A-001 (E-002) | EI-06, A-001 |
| EI-08 | govsec | Risk classes and promotion policy (G-001) | EI-01 |
| EI-09 | govsec | Sanitisation and injection gate for drafts, including model-generated code (G-002) | EI-02 |
| EI-10 | govsec | Grants for a promoted agent, and the owner review workflow (G-003) | EI-08 |
| EI-11 | orchestrator | Intent intake and authentication of the entity (O-001) | EI-01, EI-10 |
| EI-12 | orchestrator | Planner: parts found, gaps identified, draft requested (O-002) | EI-04, EI-11 |
| EI-13 | orchestrator | Returns parts and gaps to the entity; accepts a submitted draft, or a platform-draft request from the entity (O-003) | EI-02, EI-12 |
| EI-14 | orchestrator | Verification run and promotion decision (O-004) | EI-03, EI-07, EI-09, EI-08 |
| EI-15 | orchestrator | Spin-up of a promoted agent, and status events to the entity (O-005) | EI-14, EI-10 |

### Order

1. Contracts first: EI-01 and EI-02. Nothing else can be specified without them.
2. Governance policy and validation in parallel: EI-08, EI-09, EI-03, EI-04, EI-06.
3. Trials and composition: EI-07, EI-05, EI-10.
4. The orchestrator, last: EI-11 to EI-15.
5. The platform-draft request (entity has no LLM) is last of all, because it depends on the model router, which sits outside this pillar.

### Repositories

`taffee-orchestrator` and `taffee-governance` are empty. They need their own roadmaps before any of O-001 to O-005 or G-001 to G-003 can be built. The entries above are the starting point for those roadmaps.
