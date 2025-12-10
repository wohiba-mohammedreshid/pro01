from sqlalchemy import MetaData, Table, Column, Integer, String, TIMESTAMP, ForeignKey, Text, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

metadata = MetaData()

items = Table(
    'items', metadata,
    Column('id', UUID(as_uuid=True), primary_key=True),
    Column('sku', String, nullable=False),
    Column('name', String, nullable=False),
    Column('description', Text),
    Column('quantity', Integer, default=0),
    Column('last_seen_at', TIMESTAMP(timezone=True)),
    Column('last_seen_location', String)
)

tags = Table(
    'tags', metadata,
    Column('id', String, primary_key=True),
    Column('item_id', UUID(as_uuid=True), ForeignKey('items.id')),
    Column('type', String)
)

read_events = Table(
    'read_events', metadata,
    Column('id', Integer, primary_key=True),
    Column('tag_id', String),
    Column('gateway_id', String),
    Column('rssi', Integer),
    Column('ts', TIMESTAMP(timezone=True), server_default=func.now()),
    Column('raw', JSON)
)
