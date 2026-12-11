from fastapi import FastAPI
from app.db import Base, engine
from app.routes import links, redirect

Base.metadata.create_all(engine)

app = FastAPI(title='URL Shortener')


@app.get('/health')
def health():
    return {'status': 'ok'}


app.include_router(links.router)
app.include_router(redirect.router)
