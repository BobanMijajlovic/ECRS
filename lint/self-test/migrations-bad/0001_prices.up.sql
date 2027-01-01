-- Breaks the rules on purpose (scripts/check_selftest.sh).
CREATE TABLE Prices (
  id      INTEGER PRIMARY KEY,
  amount  REAL NOT NULL DEFAULT 0,
  note    TEXT,
  unit_id INTEGER REFERENCES Prices(id) ON DELETE CASCADE,
  made_at INTEGER NOT NULL CHECK (made_at > 0)
);
