from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import SQLModel, Field, Session, select
from typing import Optional

from database import get_session

router = APIRouter(prefix="/tips", tags=["tips"])


class Tip(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(min_length=1)
    description: str
    difficulty: str


@router.post("/")
def create_tip(tip: Tip, session: Session = Depends(get_session)):
    session.add(tip)
    session.commit()
    session.refresh(tip)
    return tip


@router.get("/")
def get_tips(session: Session = Depends(get_session)):
    return session.exec(select(Tip)).all()


@router.get("/{tip_id}")
def get_tip(tip_id: int, session: Session = Depends(get_session)):
    tip = session.get(Tip, tip_id)
    if not tip:
        raise HTTPException(status_code=404, detail="Tip not found")
    return tip


@router.put("/{tip_id}")
def update_tip(tip_id: int, data: Tip, session: Session = Depends(get_session)):
    tip = session.get(Tip, tip_id)
    if not tip:
        raise HTTPException(status_code=404, detail="Tip not found")

    tip.title = data.title
    tip.description = data.description
    tip.difficulty = data.difficulty

    session.commit()
    session.refresh(tip)
    return tip


@router.delete("/{tip_id}")
def delete_tip(tip_id: int, session: Session = Depends(get_session)):
    tip = session.get(Tip, tip_id)
    if not tip:
        raise HTTPException(status_code=404, detail="Tip not found")

    session.delete(tip)
    session.commit()
    return {"ok": True}