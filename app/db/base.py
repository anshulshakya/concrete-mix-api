from sqlalchemy.orm import DeclarativeBase

#This Base class is what every table model will inherit from, and it's what Alembic looks at to know what tables should exist.
class Base(DeclarativeBase):
    pass