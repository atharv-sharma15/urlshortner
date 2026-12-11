from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.routes import links, redirect

app = FastAPI(title='URL Shortener')


@app.exception_handler(Exception)
async def unhandled(request: Request, exc: Exception):
    return JSONResponse(status_code=500, content={'detail': 'Internal server error'})


@app.get('/health')
def health():
    return {'status': 'ok'}


app.include_router(links.router)
app.include_router(redirect.router)
