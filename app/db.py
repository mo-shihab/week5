from sqlalchemy import create_engine

DATABASE_URL = "postgresql://postgres:yourpassword@localhost:5432/mydb2"

engine = create_engine(DATABASE_URL, echo=True)
