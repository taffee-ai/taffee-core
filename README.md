# Taffee

[![GitHits index status](https://index.githits.dev/badge/repositories/github.com/taffee-ai/taffee-core/index-status.svg)](https://index.githits.dev/repositories/github.com/taffee-ai/taffee-core/)

**TAFFEE** (The Agent Factory Framework for Enterprise Enablement), called Taffee from here on, is an open framework for enterprise AI: shared organizational context, reusable AI capabilities and tools, governed execution, and verified outcomes.

**Taffee is made of several repositories**, all in the [taffee-ai](https://github.com/taffee-ai) GitHub organization. This one, `taffee-core`, is the umbrella: it holds the architecture, the roadmap, the cross-pillar decisions, the service catalog, and the stack definition. Each pillar lives in its own repository:

- [taffee-core](https://github.com/taffee-ai/taffee-core): the umbrella (this repository)
- [taffee-context](https://github.com/taffee-ai/taffee-context): Context
- [taffee-capabilities](https://github.com/taffee-ai/taffee-capabilities): Capabilities and Tools
- [taffee-governance](https://github.com/taffee-ai/taffee-governance): Governance and Security
- [taffee-orchestrator](https://github.com/taffee-ai/taffee-orchestrator): Orchestration and Runtime
- [taffee-telemetry](https://github.com/taffee-ai/taffee-telemetry): Telemetry

`taffee-core`, `taffee-context`, `taffee-capabilities`, and `taffee-orchestrator` are public. `taffee-governance` and `taffee-telemetry` are not public yet. Where each pillar stands is in [Repositories](#repositories) below.

**Status: early implementation.** The Context pillar is built in part: code graph extraction, semantic code chunks, an ingestion service, and a read-only MCP server. The Capabilities pillar has a registry service and a reviewed library. Governance has a reviewed design and no implementation. Orchestration has an early service and work manifests; see the [orchestrator status](https://github.com/taffee-ai/taffee-orchestrator#status). Everything beyond that is a plan, not an implementation claim.

## Target architecture (aspirational)

This is the architecture Taffee is working toward. It is a target, not a description of what exists today: it is aspirational, and we believe it is achievable. The pieces are built one pillar at a time, and each is checked before it counts.

![Taffee target architecture: a client or agent reaches an AI gateway, then an agent orchestrator that loops plan, authorize, execute, observe and evaluate. The orchestrator uses the context layer, the capability registry, policy and governance, a model router with model providers, and enterprise tools and data, and it emits telemetry and a response to the client.](docs/images/target-architecture-with-footer.png)

## Why Taffee

Enterprise AI teams can access capable models, but each new application still has to assemble its own context pipeline, connect tools, enforce permissions, control cost, and prove that actions produced the intended result. Repeating that work across teams slows delivery and creates inconsistent answers, duplicated spend, and hard-to-audit systems.

Taffee is intended to make the common groundwork reusable:

- **Trusted context:** give agents evidence-backed, current organizational knowledge with source links and access checks.
- **Better economics:** reuse ingestion and retrieval, assemble context within token budgets, and measure cost per correct, authorized outcome.
- **Dependable capabilities:** help teams discover, evaluate, qualify, and reuse existing models, tools, and agents before creating more.
- **Governed action:** carry identity, policy, risk limits, and decision evidence through each step of execution.
- **Verified outcomes:** check the resulting state of a workflow, recover from failures, and feed evidence back into the system.

An **open core** gives teams an inspectable, self-hostable starting point and portable contracts around sensitive data, identity, and actions. It should let them use existing models, frameworks, and enterprise systems without rebuilding the same groundwork for every use case. This is the thesis to validate, not a claim that lower cost or portability has already been demonstrated.

The first entry point is an **Organizational Context Engine** that serves a permission-aware, token-budgeted **Trusted Context Pack** to different AI consumers. The full loop then adds qualified capabilities, governed execution, and outcome evidence.

The full argument and its market evidence are in the [rationale](docs/background/rationale.md). The [industry observations](docs/background/industry-observations.md) describe the broad patterns across the industry, and the [architecture principles](docs/architecture/principles.md) describe how Taffee is designed to work alongside them.

## Repositories

| Repository | Pillar | Where it stands |
|---|---|---|
| `taffee-core` (this one) | Umbrella: architecture, roadmap, decisions, catalog, stack | Documents and the stack definition |
| `taffee-context` | Context: sources, evidence, retrieval | Built in part: code graph, semantic chunks, ingestion service, read-only MCP server |
| `taffee-capabilities` | Capabilities and Tools: discover, qualify, reuse | Registry service and library built; see its [README](https://github.com/taffee-ai/taffee-capabilities) for limits |
| `taffee-governance` | Governance and Security: identity, policy, audit | Design and contract test vectors; nothing implemented |
| `taffee-orchestrator` | Orchestration and Runtime | Early service and work manifests built and tested; see its [status](https://github.com/taffee-ai/taffee-orchestrator#status) |
| `taffee-telemetry` | Telemetry: the shared contract, test receiver and Collector (D-014) | Integration plan under review; nothing built |

## How the target maps to the repositories

How to read the target architecture figure (above) against the pillars and the repositories:

| In the figure | Pillar and repository | Where it stands today |
|---|---|---|
| Client / Agent | Consumers: IDEs, CLIs, applications, self-running agents | Context already serves a read-only MCP surface to such clients |
| AI Gateway | Governance and Security, `taffee-governance`: an external, pinned, container-hosted gateway | Design only; no gateway is built or chosen |
| Agent Orchestrator (plan, authorize, execute, observe, evaluate) | Orchestration, `taffee-orchestrator` | Early service and work manifests built; the full governed loop is not complete |
| Context Layer | Context, `taffee-context` | Built in part: code graph, semantic chunks, ingestion, read-only MCP server |
| Capability Registry | Capabilities and Tools, `taffee-capabilities` | A registry service and library are built: manifests, digests, evidence-based labels, revocation, admission, search and resolve, and sandboxed tool calls. See the [deployment limits](https://github.com/taffee-ai/taffee-capabilities#deployment-notes) |
| Policy & Governance | Governance and Security, `taffee-governance` | Design written and reviewed in part; nothing implemented |
| Enterprise Tools & Data | Tools in `taffee-capabilities`, and the enterprise's own systems | Four built-in tools are tested; the registry can run tools in its container sandbox. Credentialed enterprise tools are not built |
| Model Router and Model Providers | No home assigned; outside the capabilities pillar | Not started |
| Observability & Telemetry | Telemetry, `taffee-telemetry` (D-014). Audit stays with the call records in capabilities and the decision records in governance, joined by call identifiers | Record formats designed; the telemetry stack is not. See the [OpenTelemetry plan](https://github.com/taffee-ai/taffee-telemetry/blob/main/docs/integration-plan.md) (proposal) |
| Response to Client | Orchestrator | The early service returns work status; the full target response path is not complete |

What the figure asks of the design, which the pillar documents already hold to: nothing runs without an authorization decision; what runs is what was qualified; a revoked capability stops within a bound; credentials are short-lived and single-use; and every call leaves a record that holds references, not content.
## Runtime view

The target architecture shows what Taffee is made of and which pillar owns what. The [runtime view](docs/architecture/runtime-view.md) shows how one request is served: intent, identity, discovery, planning, resolve, authorization, context, execution, and a check of the outcome. It also lists the open points the path makes visible. How an enterprise user reaches the platform, from intent to a verified and promoted agent, is in [docs/architecture/enterprise-interaction.md](docs/architecture/enterprise-interaction.md).

## Documents

- [Rationale](docs/background/rationale.md): the enterprise need and the open-core thesis.
- [Industry observations](docs/background/industry-observations.md): broad patterns across enterprises, application platforms, cloud providers and open source.
- [Architecture principles](docs/architecture/principles.md): how Taffee is designed to work with every platform an enterprise adopts.
- [Roadmap](docs/roadmap.md): planned features, sequence, and release gates.
- [Decisions](docs/architecture/decisions.md): cross-pillar design decisions.
- [Runtime view](docs/architecture/runtime-view.md): how one request is served.
- [Enterprise interaction](docs/architecture/enterprise-interaction.md): intent records, drafting, verification and promotion.
- [OpenTelemetry integration plan](https://github.com/taffee-ai/taffee-telemetry/blob/main/docs/integration-plan.md): proposal under review, in `taffee-telemetry` (D-014).
- [Infrastructure](infra/README.md): how the services are hosted together, and how to run the stack.

## Running the stack

The stack today is the Context pillar: a graph store (Neo4j), an ingestion service that loads repositories, and an MCP service that answers agents. It runs on any machine with Docker Compose 2.20 or later.

Each pillar repository builds its own services; [infra/](infra/README.md) hosts them in one Compose file, `infra/compose.yaml`. Each replaceable part has one opinionated default, chosen with a Compose profile, and can be swapped for another implementation or for a system the enterprise already runs (D-012). Today the one replaceable part is the [graph store](infra/services/graph-store/README.md), with [Neo4j](infra/services/graph-store/neo4j/README.md) as the default.

The folders under `infra/services/` and `infra/pillars/` document each part and its implementations. There is more structure there than today's single stack needs; it is laid out for the pillars still to come. The [infrastructure README](infra/README.md) explains the layout and gives the steps to run the stack. The [service catalog](catalog/context.yaml) lists which services exist and what each one needs.

### Limits

- The MCP service connects to Neo4j with the database's admin credential. Neo4j Community has no roles, so a read-only database user is not possible on this edition. Read-only is enforced by the storage layer and by the server for every read (D-003).
- Only code repositories can be ingested today; other source types are refused.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Everyone taking part follows the [code of conduct](CODE_OF_CONDUCT.md).

To report a vulnerability, see [SECURITY.md](SECURITY.md).

## Licence

The code and documentation are licensed under the Apache License 2.0. See [LICENSE](LICENSE).

The Taffee name, logos and the TaffeeAI.com domain are not covered by that licence. See [TRADEMARKS.md](TRADEMARKS.md).
