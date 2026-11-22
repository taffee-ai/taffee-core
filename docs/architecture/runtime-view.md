# Taffee runtime view: how a request is served

Status: design. It shows the intended runtime path using the contracts already agreed (D-008, D-009, and the capabilities design). It is not a claim that the orchestrator or govsec exist. It is the companion to the stack view in the [README](../../README.md#platform-layers). The stack view says what Taffee is made of and which pillar owns what; this view says how one request moves through those pillars. Neither replaces the other.

The case drawn is the common one: every part the request needs already exists. When parts are missing, the draft, verify and promote flow in [enterprise-interaction.md](enterprise-interaction.md) runs first, then this path.

## The path

```mermaid
sequenceDiagram
    autonumber
    actor U as Entity<br/>IDE, agent, UI or CLI
    participant O as Orchestrator
    participant G as Govsec<br/>identity, policy, credentials
    participant R as Capability Registry
    participant C as Context
    participant M as Model Router
    participant T as Tools and enterprise systems

    U->>O: Intent record (objective, identity, data class, risk class, constraints)
    O->>G: Authenticate the entity. May it pursue this objective?
    G-->>O: Allow, deny, or allow with constraints

    O->>R: Search for parts that serve the objective
    R-->>O: Parts and gaps
    Note over O,U: Gaps run the draft, verify and promote flow first

    Note over G,R: Revocation runs beside this path. Govsec owns the signed feed. The registry client checks it on every resolve and fails closed when it is stale.

    loop Until the goal is met or a limit is reached
        O->>M: Plan the next action (role and data class)
        M-->>O: The next action and the capability it needs
        O->>R: Resolve the capability (version range, label floor, language)
        R-->>O: Inert match with digests verified and revocation checked, or BelowLabel, Revoked, RevocationStale
        O->>G: May this caller or delegation use it, on this resource?
        G-->>O: Allow, with a short-lived credential for one action
        O->>C: Retrieve context (permission-aware, token-budgeted)
        C-->>O: Context pack with its sources
        O->>T: Execute with the credential
        T-->>O: Result
        O->>O: Check the result against the declared postcondition
        O->>O: Write the call record (digest, label, revocation seq, grant, outcome)
    end

    O->>T: Verify the outcome by reading the resulting state
    T-->>O: State
    O-->>U: Answer, citations, action outcomes, trace and evidence
```

## What the path guarantees

| Rule | Where it is enforced |
|---|---|
| Nothing runs without a decision | The orchestrator asks govsec before each call. The registry never decides who may use a capability. |
| What runs is what was qualified | `resolve` recomputes the digests on every call and returns inert metadata. The label is computed from evidence, never read from a manifest. |
| A revoked capability stops within a bound | The revocation client is fresh to 30 seconds or fails closed. A revoked version is refused at resolve. |
| Credentials are short-lived and narrow | Govsec issues one scoped credential per action. No token is stored in the catalog or by the caller. |
| An agent never gains authority | A spawned agent acts under a delegation that can only narrow the one before it (D-008). |
| Every call leaves a record | The record names the digest, label, revocation sequence and grant, and holds no content. |
| The outcome is checked, not the answer | The last step reads the resulting state, not the model's description of it. |
| Where the LLM runs does not change trust | A draft from the entity's LLM or the platform's goes through the same verification. |

## What exists today

| Step | Pillar | State |
|---|---|---|
| Intent record and entity authentication | Orchestrator, govsec | Schema and contract designed (EI-01, D-008). Repos empty. |
| Search for parts and gaps | Capabilities | Not built (S-017, needs the registry service S-008). |
| Resolve with verified digests | Capabilities | Built as a library (S-002): list, describe, resolve. |
| Revocation check | Capabilities client, govsec feed | Client built (S-003). The feed's operator and signing are open. |
| Labels and evidence | Capabilities | Built for four tools: Validated by conformance cases, Tested by evidence (T-001). |
| Authorization decision and credential | Govsec | Contract only (D-008). Not built. |
| Context retrieval | Context | Built in part: graph store, ingestion, read-only MCP server. |
| Plan and model call | Orchestrator, model router | Not built. The router has no assigned home. |
| Execute a tool | Capabilities, tools | Library tools only. Service-mode tools (T-006) not built. |
| Postcondition check | Capabilities | Not built (S-009). |
| Call record | Capabilities | Not built (S-012). |
| Outcome verification | Orchestrator, capabilities | Not built (A-008). |
| Consumer-side check of what was published | Capabilities | Built (`capctl verify`, S-013). It is run by a person or a pipeline, not in this path. |

## Open points this view makes visible

1. **The gateway.** Rate limits, tenant isolation and token management sit in front of the orchestrator in the stack figure. No pillar owns them yet. Govsec's contract covers identity, decisions and delegations, not those.
2. **The model router.** It serves the plan step and the platform's draft. It is outside the capabilities pillar and has no assigned home yet. The design so far maps roles to routes per environment, with approvals per data class. The figure also shows cost, latency, capacity and fallback selection, which is not designed yet.
3. **Who writes the call record.** The path has the orchestrator write it, because it makes the call. Govsec's audit and capabilities' S-012 both claim records. One owner has to be named.
4. **Where evaluation sits.** The scenario trials and outcome checks have no agreed home (S-006). This path assumes the orchestrator runs the outcome check and the evaluation pillar supplies the checkers.
