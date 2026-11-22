# Taffee Consolidated Roadmap

**Status: proposed.** This document describes intended Taffee features and release gates. No item below is a claim that the feature is implemented in this repository or available to users. Sequence and scope remain subject to validation.

## Product shape

TAFFEE (The Agent Factory Framework for Enterprise Enablement), called Taffee from here on, aims to connect organizational knowledge, reusable AI capabilities, governed execution, and verified outcomes. The four platform pillars are Context, Capabilities & Tools, Governance & Security, and Orchestration & Runtime. Evaluation and deployable infrastructure support them. AI economics and evidence are measured across the system. An enterprise-ready UI is available separately; experience design and integration are outside this roadmap's scope.

The first public open-core product is an Organizational Context Engine. It should ingest versioned sources once and serve a **Trusted Context Pack** for an identified requester and task: selected evidence, source/revision, freshness, unresolved conflicts, access decision, selection rationale, and token/cost accounting. Later releases extend the same contracts to capability selection and governed action.

## Release sequence and gates

| Stage | Intended outcome | Release gate |
|---|---|---|
| 1. Context base | Versioned code context can be extracted, validated, stored, and queried. | Reproducible snapshot identity; bounded inputs; no cross-repository or cross-version leakage. |
| 2. First public open core | Authenticated consumers receive permission-aware, token-budgeted context through MCP/API. | Default-deny access, source-permission checks, audit evidence, documented installation, quality/security/cost benchmarks. |
| 3. Dependable capabilities | Models, tools, agents, and workflows are discoverable, evaluated, qualified, and reusable. | Versioned manifests, ownership, regression evidence, and explicit qualification separate from authorization. |
| 4. Governed execution | Authorized work can run through a bounded local runtime and longer-lived coordination. | Delegated identity, policy checks, budgets, recovery, and evidence survive handoffs and failures. |
| 5. Enterprise operation | The platform can be operated continuously across teams and environments. | Fleet health, permission synchronization, tenancy, reliability, administration, and cost per verified outcome are measurable. |

Internal component slices may precede a public release. A public endpoint must meet the security gate for every source and access mode it supports. Unsupported permissions must cause refusal to serve that source. Baseline security and token optimization belong in the open core; managed administration and fleet operations may be commercial.

## Detailed feature backlog

Each row is **planned**. The “Done when” column is a proposed observable result, not a report of current status.

### Context

| ID | Feature | Done when |
|---|---|---|
| C01 | Source connector contract | Connectors report stable source IDs, revisions, observation time, ownership, and permission metadata through a validated interface. |
| C02 | Repository extraction | A selected repository revision yields code entities, edges, and source locations through a replaceable extractor adapter. |
| C03 | Immutable source artifacts | Raw input and extractor version are retained so derived context can be reproduced and traced back to evidence. |
| C04 | Snapshot validation | Malformed IDs, unsafe paths, duplicate entities, dangling edges, and oversized inputs are rejected before storage. |
| C05 | Canonicalization and identity | Equivalent source snapshots produce stable normalized entities, relationships, and hashes independent of checkout location. |
| C06 | Graph storage and loading | A validated revision loads atomically and idempotently; a failed load cannot become visible as a partial snapshot. |
| C07 | Version-scoped graph retrieval | Entity, neighbor, path, dependency, and impact queries identify the repository and exact revision used. |
| C08 | Structured and semantic retrieval | Typed facts and semantic search complement graph traversal without losing source references or access limits. |
| C09 | Context assembly | Retrieval deduplicates and ranks evidence by relevance, authority, and freshness for the stated task. |
| C10 | Token-budgeted assembly | A configurable budget reduces unnecessary context while measuring answer quality and decisive-evidence coverage. |
| C11 | Trusted Context Pack | MCP/API returns a documented, portable package with evidence, versions, conflicts, access decision, selection rationale, and token/cost record. |
| C12 | Permission-aware retrieval | Source authorization is checked for the requester on each retrieval and on reuse of a cached pack. |
| C13 | Freshness and conflict model | Stale, conflicting, observed, claimed, and inferred information remain distinguishable in results. |
| C14 | Additional source classes | Documentation, runtime, cloud, incident, service-catalog, and identity sources can join the same context contracts incrementally. |
| C15 | Context economics | Repeated ingestion, retrieval, embedding, cache reuse, latency, tokens, and cost per correct authorized answer are measured. |
| C16 | Context operator interface | Operators can inspect source status, ingest revisions, query snapshots, and diagnose failures without requiring an agent. |
| C17 | Non-code repository content | Docs, images and video in a repository can be extracted by an operator-chosen model (any OpenAI-compatible URL, local or hosted) into a separate, labelled layer that never mixes into the verified code graph. Results are cached by file content, folders are opt-in, and spend is capped per repository and per run, with skipped files recorded. Decision: taffee-context `docs/design/001_context_code_graph/DECISIONS.md` 006. |
| C18 | Complete call edges | Calls made from inside nested functions appear as caller edges, checked against an independent call graph on a public repository. |
| C19 | Cross-repository questions | Caller, impact and search queries can span several repositories, each result names its repository and revision, and a benchmark shows they are answered correctly. |

### Capabilities and model lifecycle

| ID | Feature | Done when |
|---|---|---|
| P01 | Capability manifest | Models, tools, agents, workflows, MCP servers, skills, prompts, and connectors share versioned metadata, owner, interface, cost, and evidence references. |
| P02 | Local capability registry | A user can register, version, discover, and retire capabilities in a self-hosted environment. |
| P03 | Discovery and reuse | Consumers can find existing models and tools by purpose, interface, qualification, environment, policy constraints, and cost before creating equivalents. |
| P04 | Model adapters | Provider-specific requests and responses normalize into a common contract; provider errors and timeouts remain explicit. |
| P05 | Provider configuration validation | Invalid endpoints, duplicate names, unknown fields, missing model IDs, or raw credentials are rejected before invocation. |
| P06 | Provider selection | A caller can select among configured providers without embedding provider wire details in the execution runtime. |
| P07 | Tool registry and dispatcher contract | Capability definitions declare input/output schemas, idempotency, timeout, and postconditions; the runtime executes against those declarations. |
| P08 | Reference tools | Read-only repository search, file discovery, history, and context-query tools demonstrate bounded capability packaging. |
| P09 | MCP context surface | Standard clients can discover and call context retrieval without importing storage internals. |
| P10 | Agent and workflow registration | Agent entry points, dependencies, permissions, and evaluation requirements are visible before selection. |
| P11 | Capability qualification | Register, validate, evaluate, security-test, qualify, publish, observe, and revoke are separate lifecycle states. |
| P12 | Consistent data preparation | Context, development, and evaluation inputs carry transformation versions, lineage, quality results, classification, and access rules. |
| P13 | Governed model release | Existing training/deployment systems connect to shared tests, approvals, deployment records, monitoring, re-evaluation, and rollback. |

### Local execution runtime

| ID | Feature | Done when |
|---|---|---|
| R01 | Bounded execution loop | A model or agent can answer or request tools under enforced iteration, time, and resource limits. |
| R02 | Structured observations | Tool failures, timeouts, denials, and protocol errors return typed observations that a caller can inspect and recover from. |
| R03 | CLI and interactive use | One-shot and interactive runs share the same runtime contracts and report provider, tool, and limit decisions. |
| R04 | Active-run memory bounds | Context supplied to a model is compacted or the run stops explicitly when the budget cannot be met. |
| R05 | Session memory | Session continuity is bounded, versioned, and marked as lower-trust than organizational source evidence. |
| R06 | Idempotent call caching | Only declared-safe successful calls are cached; concurrent duplicates share one execution and mutable aliases are not cached blindly. |
| R07 | Parallel tool batches | Concurrent calls have explicit size and capability restrictions, ordered results, and independent failure reporting. |
| R08 | Output bounds and postconditions | Tool output size and result shape are checked before content enters the next model turn. |
| R09 | Safe subprocess execution | Commands use structured arguments and bounded execution, with no interpolation of untrusted text into a shell command. |
| R10 | Sandbox interface | Supported executions enforce filesystem, network, privilege, resource, and cleanup limits with no silent unrestricted fallback. |
| R11 | Local checkpoints | Interrupted runs can resume from validated, atomic state without duplicating already committed side effects. |
| R12 | Sub-agent execution | Delegated work has bounded scope, identity, budget, and structured return evidence. |

### Governance, security, and evidence

| ID | Feature | Done when |
|---|---|---|
| G01 | Authenticated access | Every exposed API/MCP request has an attributable caller; unsupported anonymous access is refused. |
| G02 | Default-deny source authorization | Context access respects source permissions or rejects sources whose permissions cannot be enforced. |
| G03 | Identity and delegation envelope | User, agent, delegated authority, intent, resource, and expiry survive tool and agent handoffs. |
| G04 | Policy integration | Decision and enforcement interfaces can use customer policy engines without requiring one proprietary policy language. |
| G05 | Boundary checks | Intake, action, egress, and return paths each have explicit checks and denial behavior. |
| G06 | Path and input confinement | Traversal, unsafe source paths, invalid tool arguments, and excessive inputs are rejected at their boundaries. |
| G07 | Injection and secret controls | Untrusted retrieved/model content is marked; supported checks prevent known prompt-injection and secret-leak paths from silently becoming action authority. |
| G08 | Bounded egress and output | Sensitive data and internal errors are not exposed beyond authorized destinations; outputs are limited and sanitized. |
| G09 | Economic governance | Model/tool/agent spend can be attributed and bounded by requester, task, team, and workflow. |
| G10 | Decision evidence | Every material retrieval, authorization, capability selection, action, cost, and verification step can be reconstructed. |
| G11 | Policy administration | Organization-wide approval flows, rule distribution, reporting, and enforcement-fleet management have defined operating boundaries. |
| G12 | Tenant isolation | Any multi-tenant deployment enforces storage, identity, cache, and execution separation for each supported tenant boundary. |

### Evaluation and verification

| ID | Feature | Done when |
|---|---|---|
| E01 | Versioned scenario corpus | Cases define inputs, expected outcomes, acceptable paths, limits, and safety constraints in a validated format. |
| E02 | Corpus validation | Unknown fields, duplicate IDs, missing fixtures, and invalid checker references fail before execution with precise errors. |
| E03 | Reproducible trials | Fixtures and bounded/sandboxed runs collect final outcomes and intermediate observations. |
| E04 | Deterministic checkers | Termination, tool journey, bounds, grounding, and output contracts are scored mechanically where possible. |
| E05 | Evaluation evidence | Results include source, capability, model, policy, and scenario versions needed to reproduce a trial. |
| E06 | Fingerprints and baselines | Incompatible runs cannot be compared as a regression; compatible baselines expose changed outcomes. |
| E07 | Context quality benchmark | Retrieval precision, evidence coverage, stale/conflict handling, access correctness, and answer quality are measured on representative tasks. |
| E08 | Token and cost benchmark | Quality-preserving context reduction and total cost per correct authorized answer are compared with a defined baseline. |
| E09 | Release qualification | A capability or workflow cannot be promoted without its required evaluation, security, and approval evidence. |
| E10 | Context evaluation at scale | The public evaluation is repeated on many repositories and on code the models have not memorised, with questions that need both search and the graph, slimmed graph tools, and cost counted across a whole session. Setup cost is recorded per repository (clone size, ingest time and peak memory, embedding time and peak memory, graph and chunk counts, disk growth). Method, raw runs and negative results are published. |

### Orchestration and outcomes

| ID | Feature | Done when |
|---|---|---|
| O01 | Intent record | A request states objective, requester, constraints, acceptance criteria, and risk class in a durable form. |
| O02 | Context and capability selection | Plans request authorized context and qualified capabilities with recorded reasons. |
| O03 | Cross-runtime dispatch | Work can target the native runtime or an external agent/workflow through explicit contracts. |
| O04 | Durable workflow state | Long-running work checkpoints progress, approvals, external effects, and recovery position. |
| O05 | Risk-based human judgment | Routine, uncertain, and consequential steps use different review patterns with attributable decisions. |
| O06 | Recovery and compensation | Retries do not silently duplicate effects; failures have resume, compensate, or explicit stop paths. |
| O07 | Outcome verification | Completion checks observed target state against acceptance criteria rather than relying on a successful model response. |
| O08 | Evidence feedback | Verified results, failures, and decisions update organizational context and capability evaluation with provenance. |

### Deployment and operations

| ID | Feature | Done when |
|---|---|---|
| I01 | Local development stack | Required storage and services start from documented configuration without mixing deployment files into application packages. |
| I02 | Isolated worker image | Runtime and evaluation workers run with the sandbox controls promised by their interface. |
| I03 | Service packaging | MCP/API and ingestion workers have documented configuration, health checks, and upgrade paths. |
| I04 | Connector operations | Scheduling, retries, lag, source health, and credential rotation are observable. |
| I05 | Telemetry and diagnostics | Operators can trace ingestion, retrieval, policy, execution, cost, and outcome failures across components. Delivered by `taffee-telemetry` stages O-OBS-1 to 6 (D-014). |
| I06 | Backup and recovery | Context, registry, evidence, and workflow state have documented restore and consistency checks. |
| I07 | Fleet and reliability | Distributed workers, enforcement points, upgrades, rollback, availability, and capacity are managed at enterprise scale. |

## Planning and verification rules

Before accepting a feature for a release, define its user, boundary, dependencies, smallest useful version, acceptance cases, security implications, and operating cost. Record actual implementation and verification evidence only after code exists and has been exercised. A roadmap entry or design document is never evidence of implementation.

The first public release should publish installation steps and benchmark results for at least two authorized consumers over shared versioned sources. Compare context quality, denied access behavior, tokens, total cost, and the engineering required for another team to reuse the service. Targets remain hypotheses until measured.

## Enterprise interaction (cross-pillar)

The flow in `architecture/enterprise-interaction.md`: an entity sends an intent record, parts are found or a new agent is drafted, the draft is verified, and it is promoted by risk class. These items are the gap, by owner. Each has a dependency and an exit gate in that document.

| ID | Owner | Item |
|---|---|---|
| EI-01 | umbrella | Intent record schema |
| EI-02 | umbrella | Draft contract schema and status events |
| EI-03 | capabilities | Draft validation (S-016) |
| EI-04 | capabilities | Gap detection (S-017) |
| EI-05 | capabilities | Composition into a new agent (A-009) |
| EI-06 | evaluation | Scenario generation with requester review (E-001) |
| EI-07 | evaluation | Trial runner for drafts (E-002) |
| EI-08 | govsec | Risk classes and promotion policy (G-001) |
| EI-09 | govsec | Sanitisation and injection gate for drafts (G-002) |
| EI-10 | govsec | Grants and owner review workflow (G-003) |
| EI-11 | orchestrator | Intent intake and entity authentication (O-001) |
| EI-12 | orchestrator | Planner (O-002) |
| EI-13 | orchestrator | Returns parts and gaps to the entity; accepts a submitted draft or a platform-draft request from the entity (O-003) |
| EI-14 | orchestrator | Verification and promotion (O-004) |
| EI-15 | orchestrator | Spin-up and status events (O-005) |

Order: contracts (EI-01, EI-02), then governance and validation, then trials and composition, then the orchestrator, and the platform-LLM case last. The orchestrator and govsec repositories need their own roadmaps first.

