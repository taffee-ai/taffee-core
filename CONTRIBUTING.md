# Contributing to Taffee

Thank you for your interest. Taffee is meant to be built by the people who use it: engineers inside enterprises, vendors and their partners, and the open-source community.

## Pull requests are closed for now

Taffee does not accept pull requests from outside the project yet. You are welcome to clone or fork the repository, read it and run it, but only project collaborators can open pull requests. Outside contributions will open once the Contributor License Agreement is published (see [Licence](#licence)).

## What lives in this repository

`taffee-core` is the umbrella repository. It holds the architecture, the roadmap, the cross-pillar decisions, the service catalog and the infrastructure that hosts the services. The code for each pillar lives in that pillar's own repository (see the [README](README.md#repositories)).

| To change | Go to |
|---|---|
| Architecture, principles, roadmap or background documents | `docs/` in this repository |
| A decision that affects more than one pillar | [docs/architecture/decisions.md](docs/architecture/decisions.md) |
| Which services exist | `catalog/` in this repository |
| How services are hosted together | `infra/` in this repository |
| A pillar's code, tests or Dockerfiles | That pillar's repository |

## Ways to contribute

Once outside contributions open, these are the ways in. Until then, pull requests come from project collaborators only.

- **Open an issue** to report a problem, ask a question, or propose a change before writing it.
- **Open a pull request** for documentation fixes and small, focused changes. For anything larger, start with an issue so the approach can be agreed first.
- **Add an alternative implementation.** Taffee ships one opinionated implementation of each part, and others can sit beside it (decision D-012). The interface and the adapter for a new implementation go in the pillar that uses the part, with its tests. The hosting goes in `infra/`, as a folder for the implementation and a Compose profile (see [infra/README.md](infra/README.md#replaceable-implementations)).
- **Bring back what you build.** Connectors, adapters, evaluations and patterns built inside one enterprise often help others. The [architecture principles](docs/architecture/principles.md) describe what makes a good contribution.

## Proposing a decision

Decisions that affect more than one pillar are recorded in [decisions.md](docs/architecture/decisions.md). Add a new entry at the bottom with the next number, a date, the decision, why it was made, and its status. Do not rewrite an accepted decision; add a new one that refines or supersedes it, and note that on the original.

## Writing documents

- Write plainly, for engineers who are new to the project.
- Describe what Taffee does and how it works alongside other platforms. Do not name, rank or compare vendors.
- Cite a source for every statistic, and do not state more than the source supports.
- Distinguish what is built from what is designed or planned. A design document is not evidence of implementation.
- Use lowercase file names, except for conventional root files such as `README.md` and `LICENSE`.
- Check that relative links resolve before opening a pull request.

## Infrastructure changes

Changes to `infra/` should still resolve with `docker compose config` for the default profile and with the external graph-store setting (see [infra/README.md](infra/README.md)). Say in the pull request how you checked.

## Licence

Taffee is licensed under the [Apache License 2.0](LICENSE).

Before your first pull request can be merged, you need to sign the Taffee Contributor License Agreement (CLA). There is one agreement for individuals and one for companies whose employees contribute. You sign once, and it covers all your later contributions. The agreement confirms that you have the right to submit your work, and grants the project's copyright holder the rights it needs to distribute and license it. You keep the copyright in your own contribution.

The CLA will be published, with a way to sign it from the pull request, before the project accepts outside contributions.

The Taffee name, logos and domain are not part of the licence; see [TRADEMARKS.md](TRADEMARKS.md).

## Conduct and security

Everyone taking part is expected to follow the [code of conduct](CODE_OF_CONDUCT.md). Report security issues privately, as described in [SECURITY.md](SECURITY.md), not in public issues.
