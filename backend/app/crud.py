from .db import database
from .models import items, tags, read_events
from sqlalchemy import select, insert, update, desc, text

async def list_items(limit=50, offset=0, q=None):
    if q:
        query = text("SELECT * FROM items WHERE name ILIKE :q ORDER BY name LIMIT :limit OFFSET :offset")
        return await database.fetch_all(query=query, values={'q': f'%{q}%', 'limit': limit, 'offset': offset})
    query = items.select().limit(limit).offset(offset)
    return await database.fetch_all(query)

async def get_item(item_id):
    query = items.select().where(items.c.id == item_id)
    return await database.fetch_one(query)

async def create_item(data):
    query = items.insert().values(**data).returning(items.c.id)
    return await database.execute(query)

async def list_events_for_item(tag_id, limit=50):
    query = read_events.select().where(read_events.c.tag_id == tag_id).order_by(desc(read_events.c.ts)).limit(limit)
    return await database.fetch_all(query)

async def insert_read_event(tag_id, gateway_id, rssi, raw):
    query = read_events.insert().values(tag_id=tag_id, gateway_id=gateway_id, rssi=rssi, raw=raw)
    return await database.execute(query)
