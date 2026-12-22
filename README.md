# ECRS

## Design

- [ECRS · Mali 1024×768 (15″)](https://claude.ai/artifact/9ZaMBtk4scUwAGrF52Q5sV) — the till's screens, every section, drawn for the 15″ 1024×768 till (ADR-0031). Private Claude artifact; share via its Share menu.
- [ECRS Sale Screen Concepts](https://claude.ai/artifact/WzN2QQmqeboSJZKtS89bwv) — the older canvas (16″, 11″, 9″, phone), kept, not updated since 2026-12-08.

## Database

- [Lokalna baza esir.db](https://claude.ai/artifact/UdfBovNXgRNvBCQSzWtXVA) — proposed schema of the ESIR core's local SQLite database: 31 tables in five groups (catalog, sale, journal, cashiers and devices, system), their relations, and the rules (read-only journal, merged lines and payments, money as integers). Private Claude artifact; share via its Share menu.
  - Who owns which database file (`esir.db`, `plus.db`, the L-PFR's `fiscal.db`): [ADR-0020](doc/adr/0020-five-parts.md)
  - Open decisions (journal retention, money type, deleting carts): [PLANNING.md](doc/PLANNING.md) item 9
