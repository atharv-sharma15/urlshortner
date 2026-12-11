from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from app.db import get_db
from app import services

router = APIRouter()


@router.get('/{code}')
def redirect(code: str, db: Session = Depends(get_db)):
    link = services.get_link_by_code(db, code)
    if link is None:
        raise HTTPException(status_code=404, detail='Link not found')
    return RedirectResponse(link.original_url, status_code=302)
