import logging
import random
import socket
import time

import uvicorn
from fastapi import APIRouter, FastAPI

logger = logging.getLogger(__name__)


app = FastAPI(title="My Backend")
router = APIRouter()


@router.get("/")
def index():
    """
    simply returns hello world
    """
    start_time = time.time()
    host = socket.gethostname()
    time.sleep(random.uniform(1.5, 5))
    duration = time.time() - start_time

    return {"message": "Hello world", "host": host, "latency": duration}


if __name__ == "__main__":

    app.include_router(router)
    logger.info("Backend running at port %d", 5000)
    uvicorn.run(app=app, port=5000, host="0.0.0.0")
