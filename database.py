

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "auth_token": "",
         "sync_url": "libsql://coll_5cd804dffd9040058c6f5c5c72dd9bb6-mayson.aws-ap-south-1.turso.io",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

