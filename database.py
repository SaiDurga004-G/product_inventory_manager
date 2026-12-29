import os
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker


# Read the database details from the .env file (kept next to this file)
def load_env(path=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")):
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            # values already set in the system (for example on a hosting dashboard) win
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


load_env()

db_url = URL.create(
    drivername="mysql+mysqlconnector",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST", "localhost"),
    port=os.getenv("DB_PORT", "3306"),
    database=os.getenv("DB_NAME")

)
engine = create_engine(db_url)
session = sessionmaker(autocommit=False,autoflush=False,bind=engine)
