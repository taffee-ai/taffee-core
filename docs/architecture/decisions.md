# Cross-pillar decisions

Decisions that affect more than one pillar. Pillar-specific decisions stay in that pillar's repository (for Context, `taffee-context/docs/features/*/DECISIONS.md`). Each entry records the decision, why it was made, and its status. New entries go at the bottom.

## D-001: Shared infrastructure stays in the umbrella (2026-10-14)

**Decision:** `infra/` stays in `taffee-core`. It holds resources every pillar needs, starting with Neo4j.
**Why:** The other pillars need the same database, so one owner keeps it consistent.
**Status:** Accepted. Refined by D-011.

## D-002: Service definitions live in `catalog/`, one file per pillar (2026-10-15)

**Decision:** Each pillar describes its services in `taffee-core/catalog/<pillar>.yaml`. `catalog/*.yaml` is the source of truth for which services exist, and `infra/` builds the stack from the enabled entries.
**Why:** A pillar owns its own service list, and the same files can later move into the pillar's own repository. It also gives one answer to "what services exist", which governance and discovery will need later.
**Rules:**
- Each file has a `version` field, so the format can change without breaking older files.
- The loader reads `catalog/**/*.yaml`. If one pillar outgrows a single file, its entries move to `catalog/<pillar>/<service>.yaml` without changing the loader.
- Neo4j is not a pillar service. It stays in `infra/neo4j/`, because every pillar shares it.
**Status:** Accepted. `catalog/context.yaml` is written. The Neo4j rule is refined by D-011: Neo4j is now the graph store, a backing service in `infra/services/graph-store/`.

## D-003: The MCP server is read-only, enforced by the database (2026-10-14)

**Decision:** Agents reach the graph only through the MCP server, which connects with a database user that can read but not write.
**Why:** Reads and writes need different permissions, and a database-level rule holds even if the code changes.
**Status:** Accepted. The code-level read-only rule is in place; the database user is part of the stack and not yet created.

## D-004: Ingestion is a separate, write-capable service (2026-10-15)

**Decision:** Ingestion runs as its own service with a job queue, not inside the MCP server. The MCP server stays read-only.
**Why:** Ingestion writes, needs admin access and is heavy on CPU and memory. Keeping it separate protects query traffic and the read-only rule.
**Status:** Accepted. Details are in `taffee-context/docs/features/004_context_ingestion_service/SPEC.md`.

## D-005: Licence is Apache-2.0 (2026-10-15)

**Decision:** `taffee-context` is licensed under Apache License 2.0, with a `NOTICE` file.
**Why:** It is permissive and gives an explicit patent grant, which enterprise legal teams look for.
**Status:** Accepted for the first release. Copyright holder to be confirmed before publication.

## D-006: Each pillar is its own repository (2026-10-14)

**Decision:** Pillars are separate repositories, checked out side by side in one parent folder: `taffee-core/`, `taffee-context/`, `taffee-capabilities/`, `taffee-governance/`, `taffee-orchestrator/`. Nothing is published until the base set is ready.
**Why:** Keeps each pillar's history and build separate while the umbrella holds the shared pieces.
**Status:** Accepted; the publishing rule is superseded by D-010.

## D-007: Python for all Context code (2026-10-15)

**Decision:** New Context code is Python. The existing TypeScript (ingestion, job service, chunker, storage, retrieval) migrates to Python, module by module, with the existing TypeScript tests as the specification.
**Why:** The AI tooling we depend on (Graphify, the embedding model, the MCP SDK) is Python, and so is the customer-facing command-line tooling. Keeping one language removes the hops between processes and gives one toolchain. The TypeScript layer is about 1,700 lines, so migrating it is bounded.
**Rules:**
- Hashes and identifiers (graph hash, artifact hash, chunk IDs, config hash) must match the TypeScript output exactly during migration. Golden values are taken from the TypeScript run.
- The TypeScript code is removed only after the Python version passes the same tests and produces identical snapshots.
**Status:** Accepted. Migration plan: `taffee-context/docs/features/006_python_migration/SPEC.md`.

## D-008: Governance is a contract; each deployment provides it as a library, a service, or an external system (2026-10-16)

**Decision:** govsec defines the interfaces through which the platform authenticates principals, decides what they may do, issues short-lived scoped credentials, and records delegations. Every deployment supplies an implementation of those interfaces. The implementation may be:

1. **Built by us, as a library.** For development and single-process use.
2. **Built by us, as a service.** For shared deployments, with the stack.
3. **Provided by the enterprise.** An existing identity provider and policy engine that implements the same interfaces, through an adapter we write.

The pillars depend only on the interfaces. Capabilities declares what each tool and agent requires, and consumes decisions. The orchestrator enforces each call's decision and passes delegations into spawned agents. Neither one knows which implementation is in use.

The interface contract covers:
- **Decisions:** an AuthZEN-shaped evaluation request (subject, action, resource, context) returning allow, deny, or allow with constraints. Allowed-action lists come from the search form of the same API.
- **Credentials:** a broker that exchanges an allowed decision for a short-lived token scoped to one action on one resource.
- **Delegations:** a signed chain in which each link can only narrow the one before it: the same or fewer actions, equal or smaller limits, and an expiry no later than its parent's.
- **Identity:** an authenticated principal, either a user or an agent with its own credential.

**Why:** Enterprises already have identity and policy systems, and most will not replace them. Requiring our own would block adoption. Requiring theirs would make the platform unusable without one. A contract lets either work, and keeps the pillars' code the same in both cases.

**Consequences:**
- Every deployment must state which implementation it uses, and the catalog records it, so reviews know which controls are in force.
- Our built-in implementation is the reference. Adapters for external systems are tested against the same contract tests.
- An external implementation that cannot enforce attenuation (a child never receiving more than its parent) is refused. That rule is part of the contract, not a per-deployment choice.
- Agent types: capability agents act only under a delegation from the caller and have no identity of their own. Framework agents are principals and originate delegations. This is recorded in the governance design, not here.

**Status:** Accepted. The governance design is to be written in `taffee-governance/docs/`, once that repository is set up. The contract tests are not yet written.

## D-009: Every enterprise request starts as an intent record; agents are drafted, verified and promoted before they run with platform tools (2026-10-17)

**Decision:** An external entity (IDE prompt, agent, UI or CLI) sends an intent record. If the platform lacks the parts, a new agent is drafted. The draft is verified, then promoted by risk class. The draft's LLM may be the entity's own or the platform's, and the verification is the same either way. See `enterprise-interaction.md`.
**Why:** It is the common path for every enterprise user, and it keeps trust steps independent of where the LLM runs.
**Status:** Accepted as design. Not built. Intent record, draft contract, scenario generation, sanitisation gate and promotion policy are not yet in the roadmap.

## D-010: Taffee is published under github.com/taffee-ai, private first (2026-11-11)

**Decision:** The project's public name is TAFFEE (The Agent Factory Framework for Enterprise Enablement), written Taffee in prose. Its repositories live under `github.com/taffee-ai`: `taffee-core` (this repository), `taffee-context`, `taffee-capabilities` and `taffee-governance`; `taffee-orchestrator` is created once it has code. Each repository is pushed private first, from a fresh history containing only reviewed files, and is made public only after its pre-publication checks pass: a secrets scan, no internal hosts or references, and a licence file. Every repository is licensed under Apache-2.0.
**Why:** Publishing is the way to get the work used and reviewed. Starting from reviewed files and a fresh history means nothing private reaches the organisation, even while repositories are private.
**Consequences:** Supersedes the publishing rule of D-006. Code identifiers that still carry the old working name (image tags, environment variables, command names) are renamed pillar by pillar, together with the code that uses them.
**Status:** Accepted. `taffee-core` is the first repository.

## D-011: Pillar repositories build services; `infra/` hosts them (2026-11-12)

**Decision:** Each pillar repository defines, builds and publishes its own services. `taffee-core/infra/` hosts them in one Compose file, `infra/compose.yaml`, the usual layout for projects run with Docker Compose. Folders beside it document each part: `infra/services/<role>/` for backing services that Taffee hosts but does not build, such as `graph-store/`, and `infra/pillars/<pillar>/` for each pillar's services. Building from a sibling checkout is a local development override (`infra/compose.dev.yaml`), not part of the hosting definition. The graph store is hosted by `infra/`; its contents are owned by the Context pillar, and other pillars reach them through Context's interfaces, not the database.
**Why:** Keeps building separate from hosting, so a pillar can change how it builds without touching how the platform runs. One Compose file is what contributors expect; the folders keep ownership and implementations clear.
**Consequences:** Refines D-001 and the Neo4j rule of D-002. The folder structure is ahead of today's content (one backing service, one pillar); `infra/README.md` says so. Hosting may move to its own repository once there are several hosting targets.
**Status:** Accepted. Pillar images are not published yet, so the stack runs with its development override.

## D-012: Every part has one opinionated implementation and is replaceable (2026-11-12)

**Decision:** Each part of Taffee, such as the graph store, the orchestrator loop or authorization, has an interface, one opinionated implementation that Taffee ships as the default, and room for others. The interface and the adapter for each implementation live in the pillar that uses the part, as wrapper code tested there; for the graph store, that is `taffee-context`. Hosting follows the same shape in `infra/`: a folder per role and a folder per implementation inside it, and a Compose profile per implementation, all implementations registering under the role's service name. An implementation may be external: its profile is left out and the settings point at a system the enterprise already runs. `COMPOSE_PROFILES` chooses one implementation per role.
**Why:** Enterprises arrive with systems they already run and vendors they already use. A working default lets them start; replaceable parts let them keep what they have. Keeping adapters in the pillars puts compatibility where it can be tested, and keeps `infra/` to hosting only.
**Consequences:** Neutral setting names (for example `GRAPH_STORE_URI` in place of `NEO4J_URI`) arrive with each pillar's adapters. Until then, Neo4j is the only graph-store implementation, and Context's code is written against it directly.
**Status:** Accepted. The graph store is laid out this way (`infra/services/graph-store/neo4j/`, profile `neo4j`); its interface and adapters in `taffee-context` are not written yet.

## D-013: Tools written by Taffee's agent loop become Taffee's; everything else is registered by reference (2026-11-15)

**Decision:** Three kinds of capability enter the capabilities registry, by different routes:

- **Written by Taffee's own agent loop.** An agent of this framework writes a tool and submits it with its code. The capabilities pillar builds it, tests it in a sandbox, applies Taffee's own checks and a regression suite, and on approval commits it to Taffee's tool library. From then on the code is Taffee's: Taffee owns, maintains and serves it, and the agent that wrote it is recorded as provenance only.
- **Built-in reference tools.** These are in `taffee-capabilities/library/` and change only through reviewed commits to that repository.
- **Capabilities whose code Taffee does not own:** third-party tools, external APIs, MCP servers and LLMs. These are registered by reference. They are pinned by digest or called at an endpoint, tested against their declared contract, and never copied into Taffee's library.

The capabilities pillar itself writes no tool code. The agent loop (Orchestrator) writes, and Capabilities checks, owns and serves.

**Why:** A tool Taffee runs on behalf of its users must be one Taffee can stand behind. Code written by our own agents is code we can take responsibility for, so it is held to our rules and kept in our library. Code we did not write stays at arm's length and is judged by its contract.

**Consequences:**
- Admission accepts code only from principals the authorizer recognises as Taffee agents (`taffee-capabilities` S-018).
- Library tool names are Taffee's, not the first submitter's. A new version must pass every case of earlier versions with the same major version.
- The built-in tools' names cannot be taken by submission.
- The route for external tools, APIs and models is designed in S-018 but not built. Models are the M-track.

**Status:** Accepted. Supersedes the first wording of this entry, written earlier the same day, which said only that Taffee does not create tools.

## D-014: Telemetry is its own repository, `taffee-telemetry` (2026-11-17)

**Decision:** A new repository, `taffee-telemetry`, owns the following:

- **The telemetry contract.** Service names, the attribute allow-list, closed event and reason codes, trace propagation, how traces link to `workflow_call_id` and `attempt_ref`, and pinned SDK and semantic-convention versions.
- **Shared tooling.** The per-language helpers and the OTLP test receiver.
- **The Collector.** Its image and configuration.
- **Later operations work.** Dashboards, alerts and runbooks.

Each pillar instruments its own code against that contract. `taffee-telemetry` does not instrument other pillars' code. `infra/` hosts the Collector under a Compose profile named `telemetry`, as it hosts every pillar's services (D-011, D-012). The OpenTelemetry integration plan moves to `taffee-telemetry/docs/integration-plan.md`.

**Why:** The contract has to be shared by every pillar, and the plan left open which repository would hold it. A repository of its own gives the contract one owner, and gives the shared tooling and Collector somewhere to be built and tested apart from any one pillar. The name is "telemetry" rather than "observability" because the scope is operational signals only. The audit trail stays with the Capabilities call records (S-012) and Governance's signed records, and it must work when telemetry is off, sampled or unavailable.

**Consequences:**
- The repository list in D-006 and D-010 gains `taffee-telemetry`. It is published private first, under the D-010 rules.
- The Collector is documented in `infra/pillars/telemetry/` and listed in `catalog/telemetry.yaml` once there is an image to run. Neither exists yet.
- The stages O-OBS-1 to 6 are tracked in `taffee-telemetry/docs/roadmap.md` and together deliver roadmap feature I05.
- The plan's open questions (section 6) are still open, apart from where the contract lives.

**Status:** Accepted. The repository holds documents only. The integration plan is still a proposal under review, and nothing is built.
