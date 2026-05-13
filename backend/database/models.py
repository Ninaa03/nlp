from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Boolean

from database.db import Base

class UserAnswer(Base):

    __tablename__ = "user_answers"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    category = Column(String)

    difficulty = Column(String)

    weakness = Column(String)

    question = Column(String)

    user_answer = Column(String)

    analysis = Column(String)

    is_correct = Column(Boolean)