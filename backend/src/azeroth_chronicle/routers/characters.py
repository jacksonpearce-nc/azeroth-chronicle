from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import select

from azeroth_chronicle.database import get_db
from azeroth_chronicle.models.character import Character
from azeroth_chronicle.schemas.character import CharacterCreate, CharacterResponse, CharacterUpdate

router = APIRouter(
    prefix="/characters",
    tags=["Characters"],
)


@router.post(
    "/",
    response_model=CharacterResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_character(
    character_data: CharacterCreate,
    db: Session = Depends(get_db),
):
    character = Character(**character_data.model_dump())

    db.add(character)
    db.commit()
    db.refresh(character)

    return character

@router.get(
    "/",
    response_model=list[CharacterResponse],
)
def get_characters(db: Session = Depends(get_db)):
    statement = select(Character).order_by(Character.id)

    characters = db.scalars(statement).all()

    return characters

@router.patch(
    "/{character_id}",
    response_model=CharacterResponse,
)
def update_character(
    character_id: int,
    character_data: CharacterUpdate,
    db: Session = Depends(get_db),
):
    character = db.get(Character, character_id)

    if character is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Character not found",
        )

    update_data = character_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(character, field, value)

    db.commit()
    db.refresh(character)

    return character

@router.delete(
    "/{character_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_character(
    character_id: int,
    db: Session = Depends(get_db),
):
    character = db.get(Character, character_id)

    if character is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Character not found",
        )

    db.delete(character)
    db.commit()

@router.get(
    "/{character_id}",
    response_model=CharacterResponse,
)
def get_character(
    character_id: int,
    db: Session = Depends(get_db),
):
    character = db.get(Character, character_id)

    if character is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Character not found",
        )

    return character