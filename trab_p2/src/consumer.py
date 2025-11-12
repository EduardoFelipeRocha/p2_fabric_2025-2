import json
from faststream import FastStream
from faststream.rabbit import RabbitBroker
from .database.mongo_client import corridas_collection
from .database.redis_client import incr_saldo


RABBIT_URL = "amqp://guest:guest@rabbitmq:5672/"
broker = RabbitBroker(RABBIT_URL)
app = FastStream(broker)


@broker.subscriber("corrida_finalizada")
async def handle_corrida_finalizada(body: str):
# body chega como JSON string
corrida = json.loads(body)
motorista_nome = corrida["motorista"]["nome"].lower()
valor = float(corrida["valor_corrida"])


# 1) atualizar saldo no Redis (incrbyfloat atômico)
await incr_saldo(motorista_nome, valor)


# 2) salvar/atualizar corrida no MongoDB
await corridas_collection.update_one(
{"id_corrida": corrida["id_corrida"]},
{"$set": corrida},
upsert=True,
)


# para rodar esse consumer como app FastStream:
if __name__ == "__main__":
import asyncio
asyncio.run(app.serve())