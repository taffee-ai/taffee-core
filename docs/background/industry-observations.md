# Industry Observations

**Working draft, November 2026.** These are observations of broad patterns across the industry, not assessments of any organization or product.

Enterprise AI is moving from pilots into everyday work, and it is doing so with a wide choice of capable platforms. A large enterprise today typically adopts several at once. The work happening across the industry falls into four broad patterns, and each brings real strengths.

## Enterprises building their own foundations

Some large enterprises have built internal AI platforms for their own teams. These platforms share model lifecycle management, agent context, memory, orchestration, and observability across the organization, and let domain teams contribute their own agents through shared contracts and protocols.

What they bring: proof that common infrastructure pays off when many teams build on one foundation, and working examples of federated contribution at scale.

## Enterprise application platforms adding agents

The business applications enterprises already run, for service management, customer experience, CRM, ERP, and more, are adding agents that work directly with their business objects, roles, and workflows.

What they bring: deep domain knowledge, native actions inside systems of record, prebuilt skills, governance consoles, and partner programs that help customers put agents to work where people already do their jobs.

## Cloud providers offering frameworks and managed services

Cloud providers offer open agent frameworks alongside modular managed services for runtime, memory, gateways, evaluation, and observability.

What they bring: freedom to choose models and frameworks, services that can be adopted one at a time, managed operations and reliability at scale, and pricing based on use.

## The open-source community

Open-source projects provide orchestration libraries with durable execution and human-in-the-loop steps, composable retrieval pipelines, evaluation tools, and self-hostable application platforms.

What they bring: fast progress, code that can be inspected and run anywhere, and a place for engineers to learn, experiment, and contribute.

## How the patterns meet

```mermaid
flowchart TB
    E1["Enterprises building<br/>their own foundations"]
    E2["Enterprise application<br/>platforms adding agents"]
    E3["Cloud providers:<br/>frameworks and managed services"]
    E4["Open-source<br/>community"]

    subgraph N["What every agent needs"]
        direction LR
        C["Context"]
        I["Identity and<br/>permissions"]
        R["Agent runtime"]
        V["Evidence and audit"]
    end

    S["Your systems and data"]

    E1 --> N
    E2 --> N
    E3 --> N
    E4 --> N
    N --> S
```

Taffee is designed as a shared foundation for these common needs. Its [architecture principles](../architecture/principles.md) describe how.
