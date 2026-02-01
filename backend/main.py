from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session
from database import get_db
from database import engine, Base
import models

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def read_root():
     return {"message": "Hello, World!"}

# DB 연결 테스트
@app.get("/db-test")
def test_db_connection(db: Session = Depends(get_db)):
    try:
        result = db.execute(text("select 1"))
        return {"status": "success", "db_response": result.scalar()}
    except Exception as e:
        return {"status": "fail", "error": str(e)}