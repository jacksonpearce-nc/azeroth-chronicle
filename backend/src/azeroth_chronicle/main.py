from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.orm import Session

from azeroth_chronicle.database import get_db
from azeroth_chronicle.routers.characters import router as character_router


app = FastAPI(
    title="Azeroth Chronicle",
    description="A narrative management and world-tracking application for World of Warcraft: Forever.",
    version="0.1.0",
)
app.include_router(character_router)

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/health/database")
def database_health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))

    return {"database": "connected"}