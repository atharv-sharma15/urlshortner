from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.config import BASE_URL
from app.schemas import LinkCreate, LinkOut
from app import services

router = APIRouter(prefix='/links', tags=['links'])


@router.post('', response_model=LinkOut, status_code=201)
def create(body: LinkCreate, db: Session = Depends(get_db)):
    link = services.create_link(db, str(body.url))
    return LinkOut(code=link.code, short_url=f'{BASE_URL}/{link.code}', original_url=link.original_url)
