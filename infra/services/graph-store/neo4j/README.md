# Graph store: Neo4j

Taffee's default implementation of the [graph store](../README.md). It is the service `graphdb` in [infra/compose.yaml](../../../compose.yaml), under the profile `neo4j`.

## Settings

- Neo4j 5.26 Community, pinned (`neo4j:5.26.0-community`).
- 256 MB initial heap, 512 MB maximum heap, 256 MB page cache, 1.5 GB container memory limit, one CPU.
- 30-second transaction timeout.
- Listens only on the local machine: HTTP on port 17474 and Bolt on 17687 by default (`NEO4J_HTTP_PORT`, `NEO4J_BOLT_PORT`).
- Data and logs in the named volumes `graphdb-data` and `graphdb-logs`.

## Limits of the Community edition

Neo4j Community has no roles, so a read-only database user is not possible. The MCP service connects with the admin credential, and read-only access is enforced by Context's storage layer and server instead (decision D-003).

## Running it

It runs when `COMPOSE_PROFILES` includes `neo4j`, as in [stack.env.example](../../../stack.env.example). To start only the database, add the service name to the `up` command (see [infra/README.md](../../../README.md) for the full steps):

```
docker compose -f infra/compose.yaml --env-file ~/taffee/stack.env up -d graphdb
```
