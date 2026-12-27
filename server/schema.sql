CREATE TABLE IF NOT EXISTS sessions (
  token_hash TEXT PRIMARY KEY, account TEXT NOT NULL, label TEXT NOT NULL, expires INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS session_expiry ON sessions(expires);
CREATE TABLE IF NOT EXISTS progress (
  account TEXT PRIMARY KEY, revision INTEGER NOT NULL DEFAULT 0, marks TEXT NOT NULL DEFAULT '{}'
);
-- Accounts invited to the optional planner. Holds account hashes only, never addresses.
-- The Worker also creates this table and the next one on first use.
CREATE TABLE IF NOT EXISTS planner_members (
  account TEXT PRIMARY KEY, role TEXT NOT NULL DEFAULT 'member', added_at INTEGER NOT NULL DEFAULT 0
);
-- Single-use codes that open the optional planner.
CREATE TABLE IF NOT EXISTS schedule_handoff (
  token_hash TEXT PRIMARY KEY, account TEXT NOT NULL, label TEXT NOT NULL, expires INTEGER NOT NULL
);
