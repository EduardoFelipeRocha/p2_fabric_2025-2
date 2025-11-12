from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from .models.corrida_model import Corrida
from .database.mongo_client import corridas_collection
from .database.redis_client import get_saldo
from .producer import publish_corrida_finalizada


app = FastAPI(title="TransFlow API")


@app.post("/corridas", status_code=201)
async def criar_corrida(corrida: Corrida):
# ao cadastrar, apenas publica evento; consumer fará persistência final
await publish_corrida_finalizada(corrida.dict())
return {"message": "corrida publicada para processamento assíncrono"}


@app.get("/corridas", response_model=List[Corrida])
async def listar_corridas():
docs = await corridas_collection.find().to_list(length=1000)
return docs


@app.get("/corridas/{forma_pagamento}", response_model=List[Corrida])
async def filtrar_corridas(forma_pagamento: str):
docs = await corridas_collection.find({"forma_pagamento": forma_pagamento}).to_list(length=1000)
return docs


@app.get("/saldo/{motorista}")
async def saldo_motorista(motorista: str):
saldo = await get_saldo(motorista)
return {"motorista": motorista, "saldo": saldo}