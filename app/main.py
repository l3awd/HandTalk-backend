from fastapi import FastAPI

from app.routes.hands import router as hands_router

app = FastAPI(title="HandTalk Backend")
app.include_router(hands_router)


@app.get("/")
async def health_check() -> dict[str, str]:
    return {"status": "ok", "message": "HandTalk backend is running"}

