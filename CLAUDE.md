# ECRS

- Fiscalization rules (ESIR, L-PFR, TaxCore, PURS guide, law): run the `fiscal-docs` skill with the question and the problem behind it; never answer or search them yourself. If this conversation already has the answer, reuse it.
- How competing POS systems (Teron, BokaPOS, Interpos, Galeb, ePOS, Tezga, Halkom) do something: run the `competitor-docs` skill with the part of ECRS and the question. Their practice is never a rule and changes no ADR by itself.
- Tests (`doc/testovi/` scenarios and code tests): write or change them only when the user explicitly asks, even if a skill (e.g. TDD) or a finished decision would call for them. Starting a flow (`flow-database`) is such a request, for the code tests of its part.
- Building or improving the tables of a part (cashiers, catalog…): run the `flow-database` skill.
- Database (tables, columns, indexes, migrations, the sync flag): load the `ecrs-database` skill before designing or changing them. After any such change, run the `ecrs-database-review` skill on it before reporting it as done.
- Rust (any `.rs` or `Cargo.toml`): load the `ecrs-rust` skill, with the general `rust` skill, before writing or changing it.
- Messages between the UI and the ESIR core (a command, query, event, error code, or a feature that needs one): load the `ecrs-messages` skill first.
- UI code (React/TypeScript, Kotlin/Compose): load the `ecrs-ui-code` skill before writing or changing it.
- What we have already decided about a feature or a question (ADRs, DATABASE, PLANNING): run the `adr-docs` skill; don't search all ADRs yourself. Open an ADR when its exact words matter or before amending it.
- What our screens show and do for a feature (fields, filters, actions, messages): run the `screen-docs` skill with the feature; don't open the canvas to search. It only reads.
- Screens (canvas boards, till UI): load the `ecrs-screens` skill when designing or changing UI code; hand every decided board change to the `ecrs-screens` agent in the background and go on with the user.
