from fastapi import APIRouter, Header

from config import API_KEY
from sensors.manager import get_sensor_data, update_sensor_data
from api.auth import authenticate
from pydantic import BaseModel  # for fastapi*

router = APIRouter()


class SensorUpdate(BaseModel):
    motion: bool
    event: str
    timestamp: str


@router.post("/sensor")
def receive_sensor(data: SensorUpdate, x_api_key: str = Header(...)):
    authenticate(x_api_key)
    update_sensor_data(data.model_dump())

    print(f"\n[Raspberry Pi]: {data.event} | Motion: {data.motion} | {data.timestamp}")

    return {"status": "received"}


@router.get("/sensor")
def get_sensor(x_api_key: str = Header(...)):
    authenticate(x_api_key)
    return get_sensor_data()
