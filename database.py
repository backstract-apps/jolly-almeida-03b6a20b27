

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-4ed30a5531144d2ebf8d1b6ef2109894-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzgwNjIyMTksInAiOnsicm9hIjp7Im5zIjpbIjAxOWRmY2M0LTUxMDEtN2M5OS1iMmY4LWIzMmJmMGMwOWQzOSJdfSwicnciOnsibnMiOlsiMDE5ZGZjYzQtNTEwMS03Yzk5LWIyZjgtYjMyYmYwYzA5ZDM5Il19fSwicmlkIjoiZGIxMDEwNjAtOWQ0Ny00MzI2LWFhODktZDgzODllNmM1YzJiIn0.4BGPFwq3xeaq_nRLpuuzfi8c4R0N1fRMzk0_2MoJ5G3NLz-6VYZiE_TpPj_Z9RZl4XM9h2kUAg66drTyah1cAg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

