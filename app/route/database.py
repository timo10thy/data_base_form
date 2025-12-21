import os
import time
import pymysql
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DB_USER = os.getenv('DB_USER')
DB_PASSWORD = os.getenv('DB_PASSWORD')
DB_HOST = os.getenv('DB_HOST')
DB_PORT = os.getenv('DB_PORT')
DB_DATABASE = os.getenv('DB_DATABASE')

# Retry loop to wait for MySQL to be ready

retries = 10
while retries > 0:
    try:
        conn = pymysql.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_DATABASE,
            port=int(DB_PORT)
        )
        conn.close()  # Close test connection
        break
    except pymysql.MySQLError:
        print("Waiting for database...")
        retries -= 1
        time.sleep(3)
else:
    raise Exception("Could not connect to database after several retries.")

# SQLAlchemy engine
SQLALCHEMY_DB_URL = f'mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_DATABASE}?charset=utf8mb4'
engine = create_engine(SQLALCHEMY_DB_URL, echo=True)


Session = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()
