# Security policy

## Reporting a vulnerability

Please report vulnerabilities privately, through GitHub: on this repository's **Security** tab, choose **Report a vulnerability**. Do not open a public issue, pull request or discussion for a vulnerability.

This repository holds the stack definition, the service catalog and the architecture. If the issue is in a pillar's code, report it in that pillar's repository; if you are not sure where it belongs, report it here.

A useful report says:

- which commit you tested;
- the component (see the scope below) and the file, setting or document involved;
- the steps to reproduce, and what happened compared with what you expected;
- what an attacker gains: for example a stack service reachable from another machine, a secret exposed, write access to the graph store through a read-only path, or a request that a design lets through without an authorization decision.

We will confirm that we received the report, keep you informed while we work on it, and agree with you when the details are published. We will credit you in the advisory unless you ask us not to.

## Supported versions

| Version | Supported |
|---|---|
| `main` | Yes |
| Earlier commits | No |

## Scope

In scope: everything in this repository, in particular

- **The stack definition** (`infra/compose.yaml`): a port published beyond `127.0.0.1`, a service that starts without a required secret, a secret given a default value, a source or token mount that is writable where it is mounted read-only, or a container that can reach the graph store with more access than its role needs.
- **The development override** (`infra/compose.dev.yaml`): a build that pulls code or images from somewhere other than the local `taffee-context` checkout and the pinned base images.
- **The settings template** (`infra/stack.env.example`) and the setup steps in `infra/README.md`: a secret value shipped in the template, or a step that leaves a secret in a repository, in an image or in a world-readable file.
- **The service catalog** (`catalog/`): an entry that states less access than the service has (for example a service listed as read-only that can write), or a capability entry whose digest or label does not match the verified index it was generated from.
- **The architecture and design documents** (`docs/architecture/`, `docs/roadmap.md`): a flaw in the design, such as a path in the runtime view where a call runs without an authorization decision, a revoked capability keeps running, or a record holds content where only references belong.

## Behaviour that is intentional

These are documented properties of the current stack, not vulnerabilities. Reports that show they are worse than documented are welcome.

- **Loopback only.** Every published port (graph store HTTP and Bolt, ingestion, MCP) is bound to `127.0.0.1`. A deployment that opens them to other machines puts them behind its own network controls and TLS.
- **Plain HTTP for MCP.** The MCP service serves plain HTTP on loopback. Setting up a TLS certificate is documented in `taffee-context`.
- **Shared database credential.** Neo4j Community has no roles, so the MCP service connects with the database's admin credential. Read-only access is enforced by Context's storage layer and by the server for every read (decision D-003), and the catalog records this.
- **Token handling.** The ingestion service is given only the SHA-256 hash of its admin token. MCP caller tokens are read from a file of `name token` lines that the operator keeps outside any repository and that is mounted read-only.
- **Volumes hold source content.** The graph store's volumes hold ingested repository content and are as sensitive as those repositories. `down` keeps them; `down -v` removes them.

See [infra/README.md](infra/README.md) and the [graph store notes](infra/services/graph-store/README.md#data-handling) for details.
