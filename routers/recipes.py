from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import SQLModel, Field, Session, select
from typing import Optional

from database import get_session

router = APIRouter(prefix="/recipes", tags=["recipes"])


class Recipe(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(min_length=1)
    ingredients: str
    instructions: str
    cooking_time: int = Field(gt=0)
    category: str


@router.post("/")
def create_recipe(recipe: Recipe, session: Session = Depends(get_session)):
    session.add(recipe)
    session.commit()
    session.refresh(recipe)
    return recipe


@router.get("/")
def get_recipes(session: Session = Depends(get_session)):
    return session.exec(select(Recipe)).all()


@router.get("/{recipe_id}")
def get_recipe(recipe_id: int, session: Session = Depends(get_session)):
    recipe = session.get(Recipe, recipe_id)
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return recipe


@router.put("/{recipe_id}")
def update_recipe(recipe_id: int, data: Recipe, session: Session = Depends(get_session)):
    recipe = session.get(Recipe, recipe_id)
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")

    recipe.title = data.title
    recipe.ingredients = data.ingredients
    recipe.instructions = data.instructions
    recipe.cooking_time = data.cooking_time
    recipe.category = data.category

    session.commit()
    session.refresh(recipe)
    return recipe


@router.delete("/{recipe_id}")
def delete_recipe(recipe_id: int, session: Session = Depends(get_session)):
    recipe = session.get(Recipe, recipe_id)
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")

    session.delete(recipe)
    session.commit()
    return {"ok": True}