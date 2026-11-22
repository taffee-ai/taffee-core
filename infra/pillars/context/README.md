# Context pillar services

The services of the Context pillar, run from the images that the `taffee-context` repository builds. They are defined in [infra/compose.yaml](../../compose.yaml) and always run; they need a graph store, either Taffee's default (profile `neo4j`) or one you already run.

| Service | What it does | Access to the graph store |
|---|---|---|
| `ingestion` | HTTP job queue. Each job extracts one repository at one commit, embeds it, verifies it and publishes it. Admin token required. | Writes |
| `mcp` | Read-only MCP server for agents. Bearer token per caller. | Reads |

The services are listed in the catalog at `../../../catalog/context.yaml`. Their code, Dockerfiles and tests are in `taffee-context`, which is also where the graph-store adapters will live (decision D-012).
