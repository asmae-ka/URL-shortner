from database import Base
from sqlalchemy import Column, Integer, String

#create db models using Base
class link(Base):
    __tablename__ = "link"
    id = Column(Integer, primary_key=True)
    long_link = Column(String(100))
    short_link = Column(String(100))


class click(Base):
    id = Column(Integer, primary_key=True)
    linkId = Column(Integer, primary_key=True)
    time = Column(String(100))