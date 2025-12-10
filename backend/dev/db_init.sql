CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

CREATE TABLE IF NOT EXISTS items (
  id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
  sku TEXT NOT NULL,
  name TEXT NOT NULL,
  description TEXT,
  quantity INTEGER DEFAULT 0,
  last_seen_at timestamptz,
  last_seen_location TEXT
);

CREATE TABLE IF NOT EXISTS tags (
  id TEXT PRIMARY KEY,
  item_id UUID REFERENCES items(id),
  type TEXT
);

CREATE TABLE IF NOT EXISTS read_events (
  id bigserial PRIMARY KEY,
  tag_id TEXT,
  gateway_id TEXT,
  rssi INTEGER,
  ts timestamptz DEFAULT now(),
  raw jsonb
);
