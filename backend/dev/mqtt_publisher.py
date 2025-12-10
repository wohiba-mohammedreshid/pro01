import time
import json
from paho.mqtt import client as mqtt

broker = 'localhost'
port = 1883
client = mqtt.Client('sim-pub')
client.connect(broker, port)

for i in range(5):
    payload = {
        'gateway_id': 'gw-01',
        'facility_id': 'main-warehouse',
        'reads': [
            {'tag_id': f'TAG{i+1:04d}', 'rssi': -50 + i, 'ts': None}
        ]
    }
    client.publish('facility/main-warehouse/reads', json.dumps(payload))
    print('published', payload)
    time.sleep(1)

client.disconnect()
