from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class CharacterCreate(BaseModel):
    name: str = Field(min_length=1, max_length=64)
    ruleset: str = Field(max_length=32)

    faction: str = Field(max_length=16)
    race: str = Field(max_length=64)
    character_class: str = Field(max_length=64)

    specialization: str | None = Field(default=None, max_length=64)

class CharacterUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=64)
    ruleset: str | None = Field(default=None, max_length=32)

    faction: str | None = Field(default=None, max_length=16)
    race: str | None = Field(default=None, max_length=64)
    character_class: str | None = Field(default=None, max_length=64)

    specialization: str | None = Field(default=None, max_length=64)

class CharacterResponse(BaseModel):
    id: int
    name: str
    ruleset: str
    faction: str
    race: str
    character_class: str
    specialization: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)