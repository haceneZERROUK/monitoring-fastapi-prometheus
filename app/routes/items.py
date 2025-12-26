"""Routes API pour les items"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import List

from app.database import get_session
from app.models import Item, ItemCreate, ItemUpdate, ItemResponse
from app.monitoring.metrics import (
    items_created_total,
    items_read_total,
    items_updated_total,
    items_deleted_total,
    DatabaseQueryTimer
)

router = APIRouter()


@router.post("/", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
def create_item(item: ItemCreate, db: Session = Depends(get_session)):
    """Créer un nouvel item"""
    with DatabaseQueryTimer():
        new_item = Item.model_validate(item)
        db.add(new_item)
        db.commit()
        db.refresh(new_item)
    
    items_created_total.inc()
    return new_item


@router.get("/", response_model=List[ItemResponse])
def read_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_session)):
    """Récupérer tous les items"""
    with DatabaseQueryTimer():
        statement = select(Item).offset(skip).limit(limit)
        items = db.exec(statement).all()
    
    items_read_total.inc()
    return items


@router.get("/{item_id}", response_model=ItemResponse)
def read_item(item_id: int, db: Session = Depends(get_session)):
    """Récupérer un item par ID"""
    with DatabaseQueryTimer():
        item = db.get(Item, item_id)
    
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    
    items_read_total.inc()
    return item


@router.put("/{item_id}", response_model=ItemResponse)
def update_item(item_id: int, item_update: ItemUpdate, db: Session = Depends(get_session)):
    """Mettre à jour un item"""
    with DatabaseQueryTimer():
        item = db.get(Item, item_id)
        if not item:
            raise HTTPException(status_code=404, detail="Item not found")
        
        item_data = item_update.model_dump(exclude_unset=True)
        for key, value in item_data.items():
            setattr(item, key, value)
        
        db.add(item)
        db.commit()
        db.refresh(item)
    
    items_updated_total.inc()
    return item


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int, db: Session = Depends(get_session)):
    """Supprimer un item"""
    with DatabaseQueryTimer():
        item = db.get(Item, item_id)
        if not item:
            raise HTTPException(status_code=404, detail="Item not found")
        
        db.delete(item)
        db.commit()
    
    items_deleted_total.inc()
    return None
