

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-e92491335fc241caa9b7f69c4d2f2ed2-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njc5NDI4ODQsInAiOnsicm9hIjp7Im5zIjpbIjE2MWUyZDczLTVhODQtNDEzMS05YWFhLWNjM2YyMzlhZDA0NCJdfSwicnciOnsibnMiOlsiMTYxZTJkNzMtNWE4NC00MTMxLTlhYWEtY2MzZjIzOWFkMDQ0Il19fSwicmlkIjoiNTcyMmQ2OTMtOTVhZS00NzRlLTg1ZjUtM2ZjMmNmYzc3NzMxIn0.VxOQKLQvZ_FXUH9GGcndbpbE3INgvDQelfwvjckA_ljNQ8oBB5SHciWNJjsr8OuIexqFrb8l2K82nMjW6E4KBw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

