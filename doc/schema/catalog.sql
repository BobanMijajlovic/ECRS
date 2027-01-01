-- esir.db · catalog: tax labels, units, categories, items, item_categories
-- Rules: .claude/skills/database-design and ecrs-database. Decided in ADR-0012 (amendment 2026-12-30),
-- 0013 (amendment 2026-12-30), 0034 (amendments 2026-12-29 and 2026-12-30), 0036.
-- In every table, `id` and the `_at` columns: ecrs-database sections 4 and 5, ADR-0006
-- (amendments 2026-12-04, 2026-12-29, 2026-12-30).
-- Money is the value × 100. Time is Unix seconds, UTC (the CHECK refuses milliseconds; it holds
-- only the range, never one time against another: the till's clock may be set back).
-- Every CHECK is named <table>_<column>_<what it guards>, so a refused write says which rule.
-- Ids of shared tables are origin × 2^32 + running number (origin 0 = web, N = till).
-- A name has no space at its ends and no invisible character (ADR-0034, amendment 2026-12-30).
-- `name_key` is the name in the ADR-0035 key (lower case, č/ć→c, š→s, ž→z, đ→dj, only letters
-- and digits). SQL can't compute it: the core writes it with every name.
-- Sizes: to be measured again by the review (items gained `name_key` and `made_on_till`).
-- Nothing here grows with receipts.

-- Tax labels the PFR returned in /status. An item points here, so a changed rate touches no item.
-- A label's rates are in `tax_label_rates`, one row per change (ADR-0012, amendment 2026-12-30).
-- Owner: till (push). Queries: all labels for the article form and the Oznaka filter.
-- A few rows: read whole, no index, also none on the unsynced rows.
CREATE TABLE tax_labels (
  id         INTEGER PRIMARY KEY,                                     -- running number on the till
  label      TEXT    NOT NULL UNIQUE                                  -- ADR-0012: the PFR's label as returned, 1 to 4 characters, e.g. Ђ
               CONSTRAINT tax_labels_label_no_nul CHECK (instr(CAST(label AS BLOB), x'00') = 0)  -- a NUL would end length()
               CONSTRAINT tax_labels_label_length CHECK (length(label) BETWEEN 1 AND 4),
  returned   INTEGER NOT NULL CONSTRAINT tax_labels_returned_yes_no CHECK (returned IN (0,1)), -- ADR-0012: 1: in the PFR's newest set; 0: kept for old articles and sales, can't be sold
  allowed    INTEGER NOT NULL CONSTRAINT tax_labels_allowed_yes_no CHECK (allowed IN (0,1)), -- ADR-0034: 1: the shop may use it
  created_at INTEGER NOT NULL CONSTRAINT tax_labels_created_at_range CHECK (created_at BETWEEN 0 AND 99999999999),
  updated_at INTEGER NOT NULL CONSTRAINT tax_labels_updated_at_range CHECK (updated_at BETWEEN 0 AND 99999999999),
  synced_at  INTEGER CONSTRAINT tax_labels_synced_at_range CHECK (synced_at BETWEEN 0 AND 99999999999)      -- NULL: the server lacks this version
) STRICT;

-- Every rate a label has had (ADR-0012, amendment 2026-12-30): a changed rate is a new row,
-- the earlier rows stay. The rate in use is the newest row of the label. Travels with its
-- label: no flag and no time of its own beside `valid_from`.
-- Queries: the newest rate of a label (primary key, read backwards); a label's history.
CREATE TABLE tax_label_rates (
  tax_label_id INTEGER NOT NULL REFERENCES tax_labels(id),
  valid_from   INTEGER NOT NULL CONSTRAINT tax_label_rates_valid_from_range CHECK (valid_from BETWEEN 0 AND 99999999999), -- from when the rate is used
  rate         INTEGER NOT NULL CONSTRAINT tax_label_rates_rate_range CHECK (rate BETWEEN 0 AND 10000), -- percent × 100, two decimals (20 % = 2000)
  PRIMARY KEY (tax_label_id, valid_from)
) STRICT, WITHOUT ROWID;

-- Units of measure. Ids 1–4 are built in and are never deleted or renamed.
-- Owner: server (pull; a unit added on the till is pushed). Queries: all units.
-- A few rows: read whole, no index on the unsynced rows.
CREATE TABLE units (
  id         INTEGER PRIMARY KEY,
  name       TEXT    NOT NULL                                         -- as printed: "Naziv /kom"
               CONSTRAINT units_name_no_nul CHECK (instr(CAST(name AS BLOB), x'00') = 0)
               CONSTRAINT units_name_length CHECK (length(name) BETWEEN 1 AND 3)
               CONSTRAINT units_name_letters_digits CHECK (name NOT GLOB '*[^A-Za-z0-9ČĆŠĐŽčćšđž]*')
               CONSTRAINT units_name_no_leading_digit CHECK (name NOT GLOB '[0-9]*'),
  name_key   TEXT    NOT NULL CONSTRAINT units_name_key_length CHECK (length(name_key) BETWEEN 1 AND 6), -- for "same unit": PAK = pak
  deleted_at INTEGER CONSTRAINT units_deleted_at_range CHECK (deleted_at BETWEEN 0 AND 99999999999),    -- NULL: in use
  created_at INTEGER NOT NULL CONSTRAINT units_created_at_range CHECK (created_at BETWEEN 0 AND 99999999999),
  updated_at INTEGER NOT NULL CONSTRAINT units_updated_at_range CHECK (updated_at BETWEEN 0 AND 99999999999),
  synced_at  INTEGER CONSTRAINT units_synced_at_range CHECK (synced_at BETWEEN 0 AND 99999999999),
  CONSTRAINT units_built_in_fixed CHECK (id > 4 OR (deleted_at IS NULL AND name IN ('kom', 'kg', 'l', 'm') AND name = name_key))
) STRICT;
-- "PAK" next to "pak" is refused (ADR-0034); a deleted unit frees its name.
CREATE UNIQUE INDEX units_name_key ON units(name_key) WHERE deleted_at IS NULL;
INSERT INTO units (id, name, name_key, created_at, updated_at, synced_at)
VALUES (1, 'kom', 'kom', 0, 0, 0), (2, 'kg', 'kg', 0, 0, 0), (3, 'l', 'l', 0, 0, 0), (4, 'm', 'm', 0, 0, 0);

-- Categories, at most 20 per shop (the core counts them; a count can't be a CHECK).
-- Owner: server (pull; one added on the till is pushed). Queries: all categories.
-- At most 20 rows in use: read whole, no index on the unsynced rows.
CREATE TABLE categories (
  id         INTEGER PRIMARY KEY,
  name       TEXT    NOT NULL
               CONSTRAINT categories_name_no_nul CHECK (instr(CAST(name AS BLOB), x'00') = 0)
               CONSTRAINT categories_name_length CHECK (length(name) BETWEEN 1 AND 20)
               CONSTRAINT categories_name_trimmed CHECK (name = trim(name))
               CONSTRAINT categories_name_no_invisible CHECK (name NOT GLOB '*[' || char(1) || '-' || char(31) || char(127) || '-' || char(160) || char(173) || char(8203) || '-' || char(8207) || char(8232) || '-' || char(8238) || char(8288) || char(65279) || ']*'),
  name_key   TEXT    NOT NULL CONSTRAINT categories_name_key_length CHECK (length(name_key) BETWEEN 1 AND 40), -- for "same category": Kucna = Kućna
  deleted_at INTEGER CONSTRAINT categories_deleted_at_range CHECK (deleted_at BETWEEN 0 AND 99999999999),    -- NULL: in use
  created_at INTEGER NOT NULL CONSTRAINT categories_created_at_range CHECK (created_at BETWEEN 0 AND 99999999999),
  updated_at INTEGER NOT NULL CONSTRAINT categories_updated_at_range CHECK (updated_at BETWEEN 0 AND 99999999999),
  synced_at  INTEGER CONSTRAINT categories_synced_at_range CHECK (synced_at BETWEEN 0 AND 99999999999)
) STRICT;
-- "Kucna hemija" next to "Kućna hemija" is refused (ADR-0034).
CREATE UNIQUE INDEX categories_name_key ON categories(name_key) WHERE deleted_at IS NULL;

-- Articles. Owner: server (pull; an article made or changed on the till is pushed).
CREATE TABLE items (
  id              INTEGER PRIMARY KEY,
  name            TEXT    NOT NULL
                    CONSTRAINT items_name_no_nul CHECK (instr(CAST(name AS BLOB), x'00') = 0)
                    CONSTRAINT items_name_length CHECK (length(name) BETWEEN 1 AND 48)
                    CONSTRAINT items_name_trimmed CHECK (name = trim(name))
                    CONSTRAINT items_name_no_invisible CHECK (name NOT GLOB '*[' || char(1) || '-' || char(31) || char(127) || '-' || char(160) || char(173) || char(8203) || '-' || char(8207) || char(8232) || '-' || char(8238) || char(8288) || char(65279) || ']*')
                    -- never starts with a PURS code "N:" / "NN:" (ADR-0034)
                    CONSTRAINT items_name_no_purs_code CHECK (replace(name, ' ', '') NOT GLOB '[0-9]:*'
                                                          AND replace(name, ' ', '') NOT GLOB '[0-9][0-9]:*'),
  name_key        TEXT    NOT NULL CONSTRAINT items_name_key_no_nul CHECK (instr(CAST(name_key AS BLOB), x'00') = 0)
                    CONSTRAINT items_name_key_length CHECK (length(name_key) <= 96), -- ADR-0034 (2026-12-30): the name in the ADR-0035 key, for the order of the list
  plu             INTEGER CONSTRAINT items_plu_range CHECK (plu BETWEEN 1 AND 99999999), -- the article's code; NULL: it has only a barcode
  barcode         TEXT                                                -- as given, leading zeros kept; NULL: only a PLU
                    CONSTRAINT items_barcode_length CHECK (length(barcode) BETWEEN 1 AND 15)
                    CONSTRAINT items_barcode_digits CHECK (barcode NOT GLOB '*[^0-9]*'),
  gtin_key        INTEGER CONSTRAINT items_gtin_key_range CHECK (gtin_key BETWEEN 1 AND 99999999999999), -- the barcode as a full GTIN; NULL: not a GTIN
  gtin_key_second INTEGER CONSTRAINT items_gtin_key_second_range CHECK (gtin_key_second BETWEEN 1 AND 99999999999999), -- second reading of a 12-digit code (ADR-0013); NULL: none
  price           INTEGER NOT NULL CONSTRAINT items_price_range CHECK (price BETWEEN 1 AND 9999999999), -- ADR-0034 (2026-12-30): gross, × 100; 0,01 to 99 999 999,99
  tax_label_id    INTEGER NOT NULL REFERENCES tax_labels(id),
  unit_id         INTEGER REFERENCES units(id),                       -- NULL: "kom (bez štampe)", only the name is printed
  active          INTEGER NOT NULL CONSTRAINT items_active_yes_no CHECK (active IN (0,1)), -- 0: suspended, can't go on a receipt
  made_on_till    INTEGER NOT NULL CONSTRAINT items_made_on_till_yes_no CHECK (made_on_till IN (0,1)), -- ADR-0034 (2026-12-30): 1: made on a till; 0: came from the server
  deleted_at      INTEGER CONSTRAINT items_deleted_at_range CHECK (deleted_at BETWEEN 0 AND 99999999999), -- NULL: not deleted
  created_at      INTEGER NOT NULL CONSTRAINT items_created_at_range CHECK (created_at BETWEEN 0 AND 99999999999),
  updated_at      INTEGER NOT NULL CONSTRAINT items_updated_at_range CHECK (updated_at BETWEEN 0 AND 99999999999),
  synced_at       INTEGER CONSTRAINT items_synced_at_range CHECK (synced_at BETWEEN 0 AND 99999999999),
  CONSTRAINT items_plu_or_barcode CHECK (plu IS NOT NULL OR barcode IS NOT NULL),
  CONSTRAINT items_gtin_second_needs_first CHECK (gtin_key IS NOT NULL OR gtin_key_second IS NULL),
  CONSTRAINT items_gtin_needs_barcode CHECK (barcode IS NOT NULL OR gtin_key IS NULL)
) STRICT;
-- Every query on live articles carries `deleted_at IS NULL`, or these indexes are not used.
-- Q1 (hot, every keypad entry and scale label): the article with this PLU. A deleted article frees its PLU.
CREATE UNIQUE INDEX items_plu ON items(plu) WHERE deleted_at IS NULL AND plu IS NOT NULL;
-- Q2 (hot, every scan, step 1): the article with exactly this barcode.
-- Q7: 13-digit barcodes that start with a scale prefix (barcode >= '21' AND barcode < '22').
CREATE UNIQUE INDEX items_barcode ON items(barcode) WHERE deleted_at IS NULL AND barcode IS NOT NULL;
-- Q3 (hot, scan steps 2 and 3): the article with this GTIN. Written as two statements, or as
--   (gtin_key = ?1 AND deleted_at IS NULL) OR (gtin_key_second = ?1 AND deleted_at IS NULL);
-- `(gtin_key = ?1 OR gtin_key_second = ?1) AND deleted_at IS NULL` reads the whole table.
CREATE UNIQUE INDEX items_gtin_key ON items(gtin_key) WHERE deleted_at IS NULL AND gtin_key IS NOT NULL;
-- Q3, the second reading.
CREATE INDEX items_gtin_key_second ON items(gtin_key_second) WHERE deleted_at IS NULL AND gtin_key_second IS NOT NULL;
-- Q10: how many articles the server doesn't have yet. Costs nothing for a synced row.
CREATE INDEX items_unsynced ON items(id) WHERE synced_at IS NULL;
-- Read whole, on the settings and list screens only (1 ms on 20 000 rows): Q4 the Artikli list
-- with its filters, Q5 articles per unit (one GROUP BY), Q6 articles of a tax label.
-- The search by name is decided with the Prodaja search.

-- A live article can't point to a deleted unit. A deleted article may: that is how it was left.
CREATE TRIGGER items_insert_live_unit_only BEFORE INSERT ON items
WHEN NEW.deleted_at IS NULL AND NEW.unit_id IS NOT NULL AND EXISTS (SELECT 1 FROM units WHERE id = NEW.unit_id AND deleted_at IS NOT NULL)
BEGIN SELECT RAISE(ABORT, 'deleted unit'); END;
CREATE TRIGGER items_update_live_unit_only BEFORE UPDATE OF unit_id, deleted_at ON items
WHEN NEW.deleted_at IS NULL AND NEW.unit_id IS NOT NULL AND EXISTS (SELECT 1 FROM units WHERE id = NEW.unit_id AND deleted_at IS NOT NULL)
BEGIN SELECT RAISE(ABORT, 'deleted unit'); END;

-- A unit is deleted only when no live article uses it (ADR-0034).
CREATE TRIGGER units_delete_only_unused BEFORE UPDATE OF deleted_at ON units
WHEN NEW.deleted_at IS NOT NULL AND EXISTS (SELECT 1 FROM items WHERE unit_id = NEW.id AND deleted_at IS NULL)
BEGIN SELECT RAISE(ABORT, 'unit in use'); END;

-- Which categories an article is in (ADR-0034, amendment 2026-12-29). Travels with the item:
-- no flag and no time of its own. Deleting an article removes its rows here, in the same
-- transaction, so every row is a live article in a live category.
CREATE TABLE item_categories (
  item_id     INTEGER NOT NULL REFERENCES items(id),
  category_id INTEGER NOT NULL REFERENCES categories(id),
  PRIMARY KEY (item_id, category_id)                                  -- Q8: the categories of an article
) STRICT, WITHOUT ROWID;
-- Q9: the articles of a category (the Kategorija filter, the count on the card, "may it be deleted").
CREATE INDEX item_categories_category ON item_categories(category_id);

-- An article is deleted only after its rows here are removed, in the same transaction.
CREATE TRIGGER items_delete_only_without_categories BEFORE UPDATE OF deleted_at ON items
WHEN NEW.deleted_at IS NOT NULL AND EXISTS (SELECT 1 FROM item_categories WHERE item_id = NEW.id)
BEGIN SELECT RAISE(ABORT, 'article still in a category'); END;

-- A category is deleted only when no article is in it, and a deleted one takes no article.
CREATE TRIGGER categories_delete_only_unused BEFORE UPDATE OF deleted_at ON categories
WHEN NEW.deleted_at IS NOT NULL AND EXISTS (SELECT 1 FROM item_categories WHERE category_id = NEW.id)
BEGIN SELECT RAISE(ABORT, 'category in use'); END;
CREATE TRIGGER item_categories_live_only BEFORE INSERT ON item_categories
WHEN EXISTS (SELECT 1 FROM categories WHERE id = NEW.category_id AND deleted_at IS NOT NULL)
  OR EXISTS (SELECT 1 FROM items WHERE id = NEW.item_id AND deleted_at IS NOT NULL)
BEGIN SELECT RAISE(ABORT, 'deleted article or category'); END;
