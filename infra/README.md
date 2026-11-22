# Infrastructure

This folder defines how Taffee's services are hosted together. Each pillar repository builds and publishes its own services. This folder runs them, alongside the backing services they depend on (decision D-001).

## Layout

```
infra/
  compose.yaml           the stack: every service, with a profile for each replaceable part
  compose.dev.yaml       local override that builds pillar images from source
  stack.env.example      every setting the stack reads, with no secrets
  services/              backing services Taffee hosts but does not build, one folder per role
    graph-store/         the role: holds the Context graph
      neo4j/             Taffee's default implementation
  pillars/               the services each pillar repository builds, one folder per pillar
    context/             ingestion and MCP
```

The stack is one Compose file, the usual layout for projects run with Docker Compose. The folders under `services/` and `pillars/` document each part: what it does, who owns it, and the implementations available. They hold no Compose files today; an implementation that needs its own configuration files keeps them in its folder.

There is more folder structure than today's content needs: one backing service with one implementation, and one pillar. It is the shape the project grows into as pillars and implementations are added.

## Replaceable implementations

Taffee ships one opinionated implementation of each part, and an enterprise can replace any of them (decision D-012). In this folder that looks the same for every part:

- **A folder for the role, and a folder for each implementation inside it.** Taffee's default is always there, for example `services/graph-store/neo4j/`.
- **A Compose profile for each implementation.** The profile named after the implementation runs it, for example `neo4j`. You choose with `COMPOSE_PROFILES` in your env file.
- **Every implementation looks the same from outside.** It registers under the role's service name and is reached through the role's settings, so nothing that depends on it changes when it is swapped.
- **An implementation can be external.** If the enterprise already runs the system, leave its profile out and point the settings at that system. Nothing is started for it.

The code that makes implementations interchangeable, an interface plus an adapter per implementation, lives in each pillar's repository, where it is tested. This folder only hosts. A new implementation works only once the pillar ships the matching adapter.

## What runs today

| Service | Kind | Role | Owned by | Implementation | Profile |
|---|---|---|---|---|---|
| `graphdb` | Backing service | Stores the enterprise context graph | Hosted here; contents owned by Context | [Neo4j](services/graph-store/neo4j/README.md) 5.26 Community, the default for the [graph store](services/graph-store/README.md) | `neo4j` |
| `ingestion` | Pillar service | Loads sources into the graph store (writes) | [Context](pillars/context/README.md) | `taffee-context` image | always |
| `mcp` | Pillar service | Answers agents from the graph store (read-only) | [Context](pillars/context/README.md) | `taffee-context` image | always |

Planned, not built: an AI gateway (Governance and Security), the orchestrator, and a telemetry Collector, built by `taffee-telemetry` and hosted here under the `telemetry` profile (D-014; see the [OpenTelemetry plan](https://github.com/taffee-ai/taffee-telemetry/blob/main/docs/integration-plan.md)). They are added to `compose.yaml`, with a folder here, when there is something to run.

The service catalog (`../catalog/`) is the list of which services exist and what each one needs (decision D-002). This folder says how they run.

## Running the stack

Requires Docker Compose 2.20 or later.

Pillar images are not published yet, so today the stack runs with the dev override, which builds the images from a `taffee-context` checkout next to this repository:

```
<any folder>/
  taffee-core/       this repository
  taffee-context/    the Context code and Dockerfiles
```

1. Build the shared base image once, from the `taffee-context` folder (this downloads the pinned embedding model, so it takes a while):

   ```
   docker build -f Dockerfile.base -t aicore-base:dev .
   ```

2. Copy [stack.env.example](stack.env.example) to a file outside any repository, for example `~/taffee/stack.env`, make it readable only by you, and fill it in. It sets `COMPOSE_PROFILES=neo4j`, which runs Taffee's default graph store. To use a graph store you already run, remove that line and set `NEO4J_URI`.

3. Start the stack from the `taffee-core` folder:

   ```
   docker compose -f infra/compose.yaml -f infra/compose.dev.yaml \
     --env-file ~/taffee/stack.env up -d --build
   ```

   Once images are published, the override is dropped:
   `docker compose -f infra/compose.yaml --env-file ~/taffee/stack.env up -d`

4. Check it is up:

   ```
   curl http://127.0.0.1:8790/healthz                                   # ingestion: {"ok":true}
   curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8775/mcp   # MCP: 401 without a token
   ```

5. Stop it with the same `-f` and `--env-file` options and `down`. Data lives in named Docker volumes and survives a restart.

Loading repositories, querying through MCP and running the tests are documented in `taffee-context`.

## Earlier names

The stack's project name (`aicore`), the image tags, and some environment variables still carry the project's earlier working name. They are renamed pillar by pillar, together with the code that uses them (decision D-010). The project name is kept for now because Docker names volumes after it; changing it would start an existing installation with empty volumes.
