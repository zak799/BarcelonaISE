import cv2
import pygame
import uvicorn

from fastapi import FastAPI

from ai.llm import llm
from api.routes import router

pygame.mixer.init()

app = FastAPI()
app.include_router(router)


@app.get("/health")
def health():
    return {"status": "online", "model": "Qwen3-8B"}


def serve():
    print("Starting Barcelona API")
    print("API: http://0.0.0.0:8000")
    print("Dashboard: http://10.213.16.229:8000/dashboard")

    try:
        uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
    finally:
        llm.close()
        pygame.mixer.quit()
        cv2.destroyAllWindows()
        print("Barcelona stopped")

    # omitted text interaction to allow fastapi on main thread


if __name__ == "__main__":
    serve()
