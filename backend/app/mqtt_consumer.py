import os
import json
import asyncio
from paho.mqtt import client as mqtt_client
from .db import database
from .crud import insert_read_event
from .main import manager

MQTT_BROKER = os.getenv('MQTT_BROKER', 'mosquitto')
MQTT_PORT = int(os.getenv('MQTT_PORT', 1883))
TOPIC = 'facility/+/reads'

client = mqtt_client.Client()

def on_connect(client, userdata, flags, rc):
    print('Connected to MQTT broker with rc', rc)
    client.subscribe(TOPIC)

def on_message(client, userdata, msg):
    try:
        payload = json.loads(msg.payload.decode())
    except Exception as e:
        print('invalid payload', e)
        return
    asyncio.get_event_loop().create_task(process_telemetry(payload))

client.on_connect = on_connect
client.on_message = on_message

def start_mqtt_loop():
    try:
        client.connect(MQTT_BROKER, MQTT_PORT)
        client.loop_start()
    except Exception as e:
        print('Could not connect to MQTT broker', e)

async def process_telemetry(payload: dict):
    gateway_id = payload.get('gateway_id')
    facility_id = payload.get('facility_id')
    reads = payload.get('reads', [])
    for r in reads:
        tag_id = r.get('tag_id')
        rssi = r.get('rssi')
        raw = r
        await insert_read_event(tag_id, gateway_id, rssi, raw)
        # Broadcast simple update
        await manager.broadcast({'type':'item.update','payload':{'tag_id': tag_id, 'gateway_id': gateway_id, 'rssi': rssi}})
