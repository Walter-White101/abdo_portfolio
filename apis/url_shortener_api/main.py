from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas, utils
from database import engine, SessionLocal
from fastapi.responses import RedirectResponse

models.Base.metadata.create_all(bind=engine)

app = FastAPI()
DOMAIN = "http://localhost:8000/"

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/shorten", response_model=schemas.URLResponse)
def shorten_url(data: schemas.URLCreate, db: Session = Depends(get_db)):
    code = utils.generate_short_code()
    db_url = models.URL(
        original_url=data.original_url,
        short_code=code,
        password=data.password
    )
    db.add(db_url)
    db.commit()
    db.refresh(db_url)
    return {"short_url": DOMAIN + code}

@app.get("/{code}")
def redirect_to_url(code: str, password: str = None, db: Session = Depends(get_db)):
    db_url = db.query(models.URL).filter(models.URL.short_code == code).first()
    if not db_url:
        raise HTTPException(status_code=404, detail="URL not found")
    if db_url.password and db_url.password != password:
        raise HTTPException(status_code=403, detail="Wrong password")
    db_url.clicks += 1
    db.commit()
    return RedirectResponse(db_url.original_url)
