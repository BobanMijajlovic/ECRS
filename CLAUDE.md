# ECRS

- Fiscalization rules (ESIR, L-PFR, TaxCore, PURS guide, law): run the `fiscal-docs` skill with the question and the problem behind it; never answer or search them yourself. If this conversation already has the answer, reuse it.
- Tests (`doc/testovi/` scenarios and code tests): write or change them only when the user explicitly asks, even if a skill (e.g. TDD) or a finished decision would call for them.
- Screens (canvas boards, till UI): load the `ecrs-screens` skill when designing or changing UI code; hand every decided board change to the `ecrs-screens` agent in the background and go on with the user.
