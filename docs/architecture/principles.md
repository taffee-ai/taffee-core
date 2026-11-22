# Architecture Principles

**Working draft, November 2026.**

Taffee's aim is to let an enterprise adopt AI platforms at scale, side by side, with confidence: business applications with agents built in, cloud services, open-source frameworks, and its own work. These principles are how the architecture is designed to make that possible. Design decisions in [decisions.md](decisions.md) are expected to follow them.

## The principles

**Every platform is a first-class participant.** Business applications, cloud services, open-source frameworks, and in-house agents connect to Taffee and are served by it. Taffee supplies shared context, identity, policy, and evidence so each platform can do what it does best.

**Opinionated by default, open by design.** Taffee ships its own opinionated implementation of each module, so a team can run a working foundation without assembling one. The architecture around those modules is open: any vendor, team, ecosystem, or open-source project can add its own implementation as an alternative choice.

**Standard interfaces between the parts.** The goal is to standardize as many interfaces between pillars and components as possible. Today Taffee uses MCP, A2A, APIs, and OpenTelemetry. This is early work, and the set of standard interfaces will grow as the pillars mature.

**Trust is foundational.** Identity, policy, and governance are part of the foundation, not added later. Taffee provides one implementation of each, and others can plug in theirs.

**Your assets stay yours.** Organizational context, policies, capability records, and evidence live in the foundation the enterprise owns. Adding, combining, or changing platforms builds on what is already there.

**Easy to adopt, easy to step away from.** This applies to Taffee itself. An enterprise should be able to adopt one part of Taffee without the rest, and should be able to move on with its context, policies, and records intact if its needs change.

**Efficiency is part of the open core.** Efficient ingestion, deduplication, retrieval, caching, and assembling context within a token budget are open source. The measure that matters is the cost of each correct, authorized answer or completed task, alongside answer quality.

**An open reference design.** Engineers can read the architecture, contracts, and decisions; run the parts that exist on their own machines; question the parts that are still designs; and contribute improvements back.

**Intelligence works inside good engineering.** Models reason and propose. The foundation keeps work safe, repeatable, recoverable, and verifiable through data integrity, identity, state, coordination, authorization, recovery, and observability. Verification can use automated checks, model evaluations, or human judgment, depending on what is at stake.

## The target architecture

![Taffee target architecture: a client or agent reaches an AI gateway, then an agent orchestrator that loops plan, authorize, execute, observe and evaluate. The orchestrator uses the context layer, the capability registry, policy and governance, a model router with model providers, and enterprise tools and data, and it emits telemetry and a response to the client.](../images/target-architecture-with-footer.png)

This is the architecture Taffee is working toward, not a description of what exists today. The [README](../../README.md) has current status.

## Your engineers and your vendors, on one foundation

An enterprise's own engineers know its systems, its data, its identity model, its approval chains, and where the exceptions are. Vendors and their partners know their platforms deeply, and many offer engineers who work alongside customers to put those platforms to use.

Both kinds of knowledge matter, and they work best on common ground. When in-house engineers and vendor specialists build on a shared foundation the enterprise owns:

- **Work compounds.** An integration built for one platform's agents also serves the next, because the context, identity mappings, and policies it relies on are shared.
- **Knowledge stays.** What engineers learn during a rollout is captured in adapters, policies, tests, and records that remain with the organization.
- **Each party does its best work.** Vendor specialists focus on their platform's strengths. In-house engineers focus on what is unique to the business: its outcomes, its risk boundaries, and its processes.
- **The next rollout is easier.** Each deployment leaves reusable pieces behind, so the second and third platform go in faster than the first.

Taffee aims to give in-house engineers that foundation: a framework that handles the repeatable groundwork, so they can spend their time on what only they can do and work hand in hand with the platforms their organization chooses.

## Start anywhere

Taffee is designed so an enterprise can start with whichever pillar matters most to it, and add the others when it is ready:

- **Context:** bring the organization's code, documents, and operational knowledge together once, keep it current, and serve it to any agent with its sources and permissions attached.
- **AI gateway:** route model and tool calls through one point that checks who is asking and records what happened.
- **Capability registry:** keep a shared catalog of the tools, models, and agents teams already have, with evidence of what each has been tested for.
- **Governance:** apply identity, permissions, and policy consistently, wherever an agent runs.
- **Observability:** keep one record of what agents did and why, across every platform.

Each pillar is meant to be useful on its own and to work with the platforms already in place. Today the Context pillar is built in part and the capabilities library is built and reviewed; the other pillars are designs.

## Growing with vendors

As adoption grows, there are natural moments when bringing in a platform or managed service adds the most value. The foundation keeps what the enterprise has built, so each addition starts from a strong position.

| When | What a platform or service adds | What the foundation keeps for you |
| --- | --- | --- |
| Operations need more hands | Managed runtime, upgrades, monitoring, and support | Context, capability definitions, and records of outcomes |
| Availability or geographic reach grows | Distributed operation and reliability commitments | Acceptance criteria and recovery requirements |
| A business application becomes central to a workflow | Native actions, business-object knowledge, and domain expertise | Shared evidence and capability records across applications |
| Governance needs grow beyond local tooling | Central inventory, administration, and reporting | Identity and policy mappings, and readable execution records |
| Workload economics change | Efficient specialized services and negotiated rates | Comparable measurements of cost and quality |

The right moment to add a service is when its value to the enterprise outweighs the effort of adopting and running it. With a working foundation in place, that decision can be made calmly, based on evidence from the enterprise's own use.

## Contributing back

When an engineer solves a problem for their own organization, the general part of that solution can help everyone. These are the areas where contributions would help most:

| Area | Value to everyone | How we would show it works |
| --- | --- | --- |
| Source adapters and evidence formats | Load each source once, with its origin, version, and freshness kept | One ingestion path serving agents built on two different frameworks |
| Permission-aware context retrieval | Share knowledge while respecting each source's access rules | Allow and deny tests across two identity systems |
| Capability records with test evidence | Reuse tools with documented acceptance criteria | The same tool discovered and evaluated from two runtimes |
| Alternative module implementations | Let each enterprise use the flavor that fits its ecosystem | An alternative implementation passing the same interface tests as Taffee's own |
| Export and import of context and outcomes | Carry accumulated knowledge between environments | A deployment rebuilt from exports, with evidence still traceable |
| Evaluation fixtures and cost accounting | Make quality and cost claims reproducible | Published task success, engineering effort, and full cost assumptions |

Contributions flow both ways: engineers bring improvements back to the shared design, and take a stronger foundation home to their organizations.
