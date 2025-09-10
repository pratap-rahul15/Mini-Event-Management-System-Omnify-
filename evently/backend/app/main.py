from fastapi import FastAPI
from app import models
from app.database import engine
from app.events_router import router as events_router
from app.routers.registration_router import router as registration_router

app = FastAPI(title="Evently - Mini Event Management")

# Routers
app.include_router(events_router)
app.include_router(registration_router)

@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(models.Base.metadata.create_all)
