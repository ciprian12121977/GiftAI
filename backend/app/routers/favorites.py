
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import FavoriteGift
from app.services.gift_catalog import GIFT_CATALOG


router = APIRouter(
    prefix="/favorites",
    tags=["favorites"]
)


def find_gift(gift_id: int):
    for gift in GIFT_CATALOG:
        if gift["id"] == gift_id:
            return gift

    raise HTTPException(
        status_code=404,
        detail="Cadoul nu exista in catalog."
    )


@router.get("")
def list_favorites(db: Session = Depends(get_db)):
    favorites = db.scalars(
        select(FavoriteGift).order_by(
            FavoriteGift.created_at.desc()
        )
    ).all()

    return [
        find_gift(favorite.gift_id)
        for favorite in favorites
    ]


@router.post("/{gift_id}", status_code=201)
def add_favorite(
    gift_id: int,
    db: Session = Depends(get_db)
):
    gift = find_gift(gift_id)

    favorite = FavoriteGift(gift_id=gift_id)

    db.add(favorite)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Cadoul este deja la favorite."
        )

    return gift


@router.delete("/{gift_id}")
def delete_favorite(
    gift_id: int,
    db: Session = Depends(get_db)
):
    favorite = db.scalar(
        select(FavoriteGift).where(
            FavoriteGift.gift_id == gift_id
        )
    )

    if favorite is None:
        raise HTTPException(
            status_code=404,
            detail="Cadoul nu este la favorite."
        )

    db.delete(favorite)
    db.commit()

    return {"message": "Cadoul a fost eliminat."}
