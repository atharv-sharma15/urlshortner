from urllib.parse import urlparse
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import get_db
from app.config import BASE_URL
from app.schemas import LinkCreate, LinkOut
from app import services

router = APIRouter(prefix='/links', tags=['links'])


@router.post('', response_model=LinkOut, status_code=201)
def create(body: LinkCreate, db: Session = Depends(get_db)):
    if urlparse(str(body.url)).netloc == urlparse(BASE_URL).netloc:
        raise HTTPException(status_code=400, detail='Cannot shorten a link to this service')
    link = services.create_link(db, str(body.url), body.expires_in_days)
    return LinkOut(code=link.code, short_url=f'{BASE_URL}/{link.code}', original_url=link.original_url)
