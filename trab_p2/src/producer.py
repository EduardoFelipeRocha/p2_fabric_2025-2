import os
import json
from faststream import FastStream
from faststream.rabbit import RabbitBroker


RABBIT_URL = os.getenv("RABBIT_URL", "amqp://guest:guest@rabbitmq:5672/")
broker = RabbitBroker(RABBIT_URL)
app = FastStream(broker)


async def publish_corrida_finalizada(corrida: dict):
# publica como JSON no routing key 'corrida_finalizada'
await broker.publish(json.dumps(corrida), "corrida_finalizada")