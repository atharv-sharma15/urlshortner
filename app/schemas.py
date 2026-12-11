from pydantic import BaseModel, HttpUrl, Field


class LinkCreate(BaseModel):
    url: HttpUrl
    expires_in_days: int | None = Field(default=None, ge=1, le=365)


class LinkOut(BaseModel):
    code: str
    short_url: str
    original_url: str
