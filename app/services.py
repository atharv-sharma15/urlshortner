import secrets
import string
from sqlalchemy.orm import Session
from app.models import Link

ALPHABET = string.ascii_letters + string.digits


def make_code(length=6):
    return ''.join(secrets.choice(ALPHABET) for _ in range(length))


def create_link(db: Session, url: str) -> Link:
    code = make_code()
    while db.query(Link).filter(Link.code == code).first():
        code = make_code()
    link = Link(code=code, original_url=url)
    db.add(link)
    db.commit()
    db.refresh(link)
    return link


def get_link_by_code(db: Session, code: str):
    return db.query(Link).filter(Link.code == code).first()
