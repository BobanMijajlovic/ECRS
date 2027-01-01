-- Keeps every rule (scripts/check_selftest.sh).
CREATE TABLE units (
  id         INTEGER PRIMARY KEY,
  name       TEXT    NOT NULL CONSTRAINT units_name_length CHECK (length(name) BETWEEN 1 AND 3),
  created_at INTEGER NOT NULL CONSTRAINT units_created_at_range CHECK (created_at BETWEEN 0 AND 99999999999)
) STRICT;
INSERT INTO units (id, name, created_at) VALUES (1, 'kom', 0);
