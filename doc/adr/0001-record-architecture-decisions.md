# ADR-0001: Record architecture decisions

- Status: Accepted
- Date: 2026-11-29

## Context

ECRS spans a Rust core, two UIs, the L-PFR, a backend and a back office. It must pass the
PURS (Tax Administration) ESIR approval. People who join later need to know why the system
looks the way it does, not only how.

## Decision

- Every significant architecture decision is a short Markdown file in `doc/adr/`, numbered
  sequentially and written from the template in `README.md`.
- **Lifecycle:**
  1. The decision is discussed first: options, recommendation and costs.
  2. It is written as an ADR with status **Proposed**.
  3. It becomes **Accepted** only after explicit agreement.
  4. An accepted ADR is never edited to change its decision. A new ADR supersedes it, and the
     old one's status becomes `Superseded by ADR-NNNN`. Fixing typos and adding links is fine.
- **One ADR is one decision.** Context, Decision, Consequences, Alternatives considered.
  Facts from the PURS guide cite the section and page.
- **`central-adr.md`:** a one-page picture of all layers. It is updated in the same change as
  any ADR that adds, moves or removes a layer or boundary.
- **Index:** `README.md` lists every ADR with its title and status.
- **Issues and code:** they reference the ADRs they implement. Work never contradicts an
  accepted ADR.

## Consequences

- Decisions can be reviewed in pull requests like code.
- A PR that contradicts an accepted ADR must include a new ADR.
- Proposed ADRs show at a glance what is still open.
