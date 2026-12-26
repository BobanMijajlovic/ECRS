# feat(customers): client model and rules in the core

- Status: approved by the user, 2026-12-12; 2026-12-22: `customers` gains `email` (optional, checked format) and `receipt_delivery` (`paper` by default, `electronic`, `both`; the last two only with an e-mail), ADR-0021 "Client form by type"; changes approved 2026-12-13; not yet on GitHub (no repository yet)
- Area: Klijenti
- Depends on: none

## Goal

The client tables in `esir.db` and every Klijenti rule in `pos-domain`, so the UI only sends commands (ADR-0020). Rules: ADR-0021 "Client form by type", "A saved client keeps its identity", "A client is deleted only if it was added on this till and no receipt carries it", "Klijenti", "Formats"; section description [sekcije/klijenti.md](../../sekcije/klijenti.md).

## Acceptance criteria

- Tables:
  - `customers`: `id` (UUID), `buyer_type` (10–40, never 11 or 15), `doc_number`, `pib` (UNIQUE, filled only for 10, 12, 14), `name`, `maticni_broj`, `dodatno` (≤ 50), `active`, `has_receipts`, `dodat_na_kasi` (bool: true when created on this till, false when it came from the server), `created_at`, `updated_at`, `synced_at`;
  - `customer_accounts`: `customer_id`, `account_number` (18 digits, UNIQUE), `bank_code`, `bank_name`;
  - `corporate_cards`: `customer_id`, `card_number` (UNIQUE), `note`, `blocked`, `sort_order`;
  - `banks`: `code`, `name`, `active`.
- Formats by type (ADR-0021 "Formats"):
  - PIB 9 digits with its check digit (ISO 7064 MOD 11,10);
  - matični broj 8 digits with its check digit (mod 11);
  - 12 is PIB 9 + JBKJS 5, stored and sent as `PIB:JBKJS`;
  - 16 BPG exactly 12 digits;
  - JMBG (11, 15) is never saved.
- The slot: `maticni_broj` only for 10, 12, 14, 16; `dodatno` only for the other types.
- Uniqueness: one PIB is one client across 10, 12 and 14; other types are unique by type and number.
- Identity lock, once saved (with or without receipts): the number (PIB, BPG, document number) never changes; every type may change the name; 10, 12, 14 and 16 may also change the matični broj (optional, entered later, same check); 12 may change its JBKJS (still required, same check: the PIB is the key, the JBKJS a fact about it); the type moves only among 10, 12 and 14, keeping the PIB (12 then needs a JBKJS; refused with `Sačuvan klijent menja vrstu samo između 10, 12 i 14.`); 16, 13, 20–23, 30–36 and 40 keep their type.
- Type change on a new (unsaved) client: the number is cleared; the slot is cleared when its meaning changes (`maticni_broj` ↔ `dodatno`), kept otherwise. A client with corporate cards can only move to 10, 12 or 14. Moving to a type without accounts drops the accounts typed so far.
- Delete: a client only when `dodat_na_kasi` is true and no receipt in this till's database carries it (otherwise it can only be deactivated, `active`); a card only when no receipt carries its number as a payment (otherwise it can only be blocked); a card's note and its active state can always change, its number never; an account can always be removed.
- Corporate cards only for 10, 12, 14; card number digits only, ≤ 13, unique across the shop.
- Accounts only for 10, 12, 14 and 16 (`accounts.add` refused for 13, 20–23, 30–36, 40: no account is kept for a natural or foreign person, ADR-0021, PLANNING 39); 3-13-2 digits, the short form padded with zeros, mod-97 checked, not on two clients; the bank comes from the first 3 digits, optional, typed only when the code is unknown.
- Commands: `customers.create`, `customers.update`, `customers.set_active`, `customers.search` (name, number, matični broj, dodatno, account, card; the Naplata searches leave inactive clients out), `customers.delete`, `cards.add`, `cards.update` (note, active), `cards.delete`, `accounts.add`, `accounts.remove`.
- Every refused rule returns its own code, which the UI turns into the message from the ADR.
- Unit tests for every rule above, with valid and invalid check digits.

## Out of scope

Sync (issue 2), how a delete reaches the server and the other tills (issue 2, PLANNING 38), the receipt fields (issue 3), import of clients, the web.
