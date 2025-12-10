import asyncio
from .db import database
from .models import items, tags, read_events
import uuid

async def seed():
    await database.connect()
    for i in range(1,11):
        item_id = str(uuid.uuid4())
        await database.execute(items.insert().values(id=item_id, sku=f'SKU-{i:03d}', name=f'Item {i}', description='Seed item', quantity=10))
        tag_id = f'TAG{i:04d}'
        await database.execute(tags.insert().values(id=tag_id, item_id=item_id, type='RFID'))
        await database.execute(read_events.insert().values(tag_id=tag_id, gateway_id='gw-seed', rssi=-55))
    await database.disconnect()

if __name__ == '__main__':
    asyncio.run(seed())
