import os

from dotenv import load_dotenv

from sqlalchemy import create_engine

from sqlalchemy.orm import sessionmaker


load_dotenv()

print("POSTGRES_DB =", os.getenv("POSTGRES_DB"))
print("POSTGRES_USER =", os.getenv("POSTGRES_USER"))
print("POSTGRES_PASSWORD =", os.getenv("POSTGRES_PASSWORD"))
print("POSTGRES_HOST =", os.getenv("POSTGRES_HOST"))
print("POSTGRES_PORT =", os.getenv("POSTGRES_PORT"))


DATABASE_URL = (

    f"postgresql://"

    f"{os.getenv('POSTGRES_USER')}"

    f":{os.getenv('POSTGRES_PASSWORD')}"

    f"@{os.getenv('POSTGRES_HOST')}"

    f":{os.getenv('POSTGRES_PORT')}"

    f"/{os.getenv('POSTGRES_DB')}"

)

engine = create_engine(
    DATABASE_URL
)

SessionLocal = sessionmaker(

    autocommit=False,

    autoflush=False,

    bind=engine

)