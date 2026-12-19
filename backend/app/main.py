from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from agent.app.cache.redis import redis
from backend.app.middleware.userMiddleware import UserMiddleware
from backend.app.routers.agent_router import router as agent_router
from backend.app.routers.auth_router import router as user_router
from backend.app.routers.feedback_router import router as feedback_router
from backend.app.routers.playlist_router import router as playlist_router

app = FastAPI(title="Music Feedback API")

API_PREFIX = "/api/web/v1"
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(UserMiddleware)
app.include_router(playlist_router, prefix=API_PREFIX)
app.include_router(user_router, prefix=API_PREFIX)
app.include_router(feedback_router, prefix=API_PREFIX)
app.include_router(agent_router, prefix=API_PREFIX)
redis.set("test:key", "hello")
print(redis.get("test:key"))
redis.delete("test:key")
