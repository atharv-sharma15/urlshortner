import secrets
import string
from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, HttpUrl

app = FastAPI()
links = {}
ALPHABET = string.ascii_letters + string.digits


def make_code(length=6):
    return ''.join(secrets.choice(ALPHABET) for _ in range(length))


class LinkIn(BaseModel):
    url: HttpUrl


@app.get('/health')
def health():
    return {'status': 'ok'}


@app.post('/links', status_code=201)
def create_link(body: LinkIn):
    code = make_code()
    while code in links:
        code = make_code()
    links[code] = str(body.url)
    return {'code': code, 'short_url': f'http://127.0.0.1:8000/{code}'}


@app.get('/{code}')
def redirect(code: str):
    url = links.get(code)
    if url is None:
        raise HTTPException(status_code=404, detail='Link not found')
    return RedirectResponse(url, status_code=302)
