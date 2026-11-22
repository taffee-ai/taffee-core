# Graph store

The graph store is a role: it holds the Context pillar's view of the enterprise. It is a backing service, which Taffee hosts and configures but does not build. Each implementation has its own folder here and its own profile in [infra/compose.yaml](../../compose.yaml). Every implementation runs as the service `graphdb`.

| Implementation | Profile | Status |
|---|---|---|
| [neo4j/](neo4j/README.md) | `neo4j` | Taffee's default. The only implementation today. |
| External | none | A graph store you already run: leave the profile out and set `NEO4J_URI`. It must be one Context's code supports, which today means Neo4j. |

## What it holds

- The code graph of each ingested repository: files, symbols and the relationships between them.
- Semantic chunks of that code, with their embeddings, for retrieval.
- Provenance for each item: which repository and which commit it came from.

Only code repositories are ingested today.

## Why a graph

Enterprise context is mostly relationships: code to services, services to owners, owners to incidents. A graph keeps those relationships as data that agents can follow, rather than leaving them to be inferred from documents.

## Who reads and writes

The Context pillar owns what is in the graph store: its schema, its writes and its provenance.

| Service | Access |
|---|---|
| `ingestion` (Context) | Writes. The only writer. |
| `mcp` (Context) | Reads only. |
| Other pillars | Through Context's interfaces, not the database directly. |

## The interface

The interface to the graph store, and the adapter code for each database, live in the Context pillar (`taffee-context`), not here (decision D-012). A new implementation needs an adapter in `taffee-context` that passes its tests, plus a folder here and a profile in `compose.yaml` to run it. Without the adapter, the database starts but Context cannot use it.

Today Context's code is written against Neo4j: its driver, its protocol (Bolt) and its query language (Cypher). Its settings carry Neo4j's name (`NEO4J_URI`, `NEO4J_USER`, `NEO4J_PASSWORD`). An implementation-independent interface, with neutral settings, comes with the adapters in `taffee-context`.

## Data handling

- The data volumes hold ingested repository content. Treat them as sensitive as the repositories themselves.
- Do not commit `.env` files or database snapshots.
- `down` keeps the volumes. To discard all ingested data, remove the volumes as well (`down -v`), which cannot be undone.
