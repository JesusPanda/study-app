CREATE TABLE IF NOT EXISTS sessions (
  token_hash TEXT PRIMARY KEY, account TEXT NOT NULL, label TEXT NOT NULL, expires INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS session_expiry ON sessions(expires);
CREATE TABLE IF NOT EXISTS progress (
  account TEXT PRIMARY KEY, revision INTEGER NOT NULL DEFAULT 0, marks TEXT NOT NULL DEFAULT '{}'
);
-- Single-use codes for the optional owner planner. The Worker also creates this table on first use.
CREATE TABLE IF NOT EXISTS schedule_handoff (
  token_hash TEXT PRIMARY KEY, account TEXT NOT NULL, label TEXT NOT NULL, expires INTEGER NOT NULL
);
