from pydantic import BaseModel
from typing import Optional

class URLCreate(BaseModel):
    original_url: str
    password: Optional[str] = None

class URLResponse(BaseModel):
    short_url: str
