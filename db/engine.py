from sqlalchemy import create_engine
from sqlalchemy.orm import Session

DATABASE_URL = "postgresql://neondb_owner:npg_V0JWLUqO3oXk@ep-rough-sea-adw3s1z3-pooler.c-2.us-east-1.aws.neon.tech/neondb"

engine = create_engine(
    DATABASE_URL,
    # connect_args={"check_same_thread": False},
    echo=False  # 關閉 SQL 查詢日誌，避免過多輸出
)

def get_db():
    """取得資料庫連線的生成器函數"""
    with Session(engine) as session:
        try:
            yield session
        finally:
            session.close()
