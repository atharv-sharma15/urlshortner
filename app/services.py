import secrets
import string
from datetime import datetime, timedelta, timezone
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.models import Link

ALPHABET = string.ascii_letters + string.digits


def make_code(length=6):
    return ''.join(secrets.choice(ALPHABET) for _ in range(length))


def create_link(db: Session, url: str, expires_in_days=None, user_id=None) -> Link:
    expires_at = None
    if expires_in_days:
        expires_at = datetime.now(timezone.utc) + timedelta(days=expires_in_days)
    for _ in range(5):
        link = Link(code=make_code(), original_url=url, expires_at=expires_at, user_id=user_id)
        db.add(link)
        try:
            db.commit()
            db.refresh(link)
            return link
        except IntegrityError:
            db.rollback()
    raise RuntimeError('Could not generate a unique code')


def get_link_by_code(db: Session, code: str):
    return db.query(Link).filter(Link.code == code).first()
