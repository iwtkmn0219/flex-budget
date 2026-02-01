# backend/database.py
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# 1. 환경변수 가져오기
raw_url = os.environ.get("DATABASE_URL")

if not raw_url:
    raise ValueError("DATABASE_URL 환경변수가 설정되지 않았습니다.")

# 2. 🛠️ 주소 변환 (여기가 핵심!)
# (1) 드라이버 교체: postgres -> postgresql+pg8000
if raw_url.startswith("postgres://"):
    database_url = raw_url.replace("postgres://", "postgresql+pg8000://", 1)
elif raw_url.startswith("postgresql://"):
    database_url = raw_url.replace("postgresql://", "postgresql+pg8000://", 1)
else:
    database_url = raw_url

# (2) ✂️ 꼬리표 자르기 (에러 원인인 sslmode 제거)
if "?" in database_url:
    database_url = database_url.split("?")[0]

# 3. 엔진 생성
# pg8000은 기본적으로 SSL 연결을 시도하므로 별도 설정 없이 생성합니다.
try:
    engine = create_engine(database_url)
except ImportError:
    print("❌ pg8000 모듈이 설치되지 않았습니다.")
    raise

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()