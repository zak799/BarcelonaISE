from fastapi import APIRouter

from api.camera import router as camera_router
from api.chat import router as chat_router
from api.dashboard import router as dashboard_router
from api.sensors import router as sensors_router
from api.voice import router as voice_router

router = APIRouter()

router.include_router(camera_router)
router.include_router(chat_router)
router.include_router(dashboard_router)
router.include_router(sensors_router)
router.include_router(voice_router)
