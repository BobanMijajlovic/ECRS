# ADR-0014: Monorepo, trunk-based development, GitHub Issues

- Status: Accepted
- Date: 2026-11-29

## Context

A change to the Rust core usually also changes both UIs and sometimes the backend.
Separate repositories would need coordinated releases for every such change.

## Decision

- **One GitHub monorepo:** `crates/`, `apps/{desktop,android,backoffice,backend}`, `doc/`.
- **Tickets:** GitHub Issues + Projects.
  - Milestones are phases. Epics are parent issues with sub-issues.
  - Labels `area:*`, `type:*`, `priority:*`, and `fiscal-impact`.
- **Splitting work:** the core ticket comes first and defines the API. The desktop and
  Android tickets follow in parallel. One ticket is one PR (1–3 days).
- **Branches and commits:**
  - Trunk-based on `main`, short-lived branches (`feat/41-fiscalize-command`), squash merge.
  - Conventional commits with the area as scope: `feat(core): …`, `fix(android): …`.
- **CI:** GitHub Actions with path filters.
  - A core change also runs the desktop and Android pipelines.
  - `main` requires a PR, one approval and green CI.
- **Releases:**
  - A tag per app (`desktop-v*`, `android-v*`, `backend-v*`).
  - Changelogs from commits (release-please).
  - A release log of fiscal-impact changes per ESIR version.

## Consequences

- One PR can change the core and its callers atomically.
- CI must stay fast through path filters and caching (Rust, Gradle).
