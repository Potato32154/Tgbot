from datetime import datetime, time
from sqlalchemy import BigInteger, String, ForeignKey, Date, Time,UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db.database import Base

class Users(Base):
    __tablename__ = 'users'
    id:Mapped[int] =mapped_column(primary_key=True)
    tg_id:Mapped[int] =mapped_column(BigInteger,unique=True)
    user_name:Mapped[str] =mapped_column(String(100),default='user')
    record_id:Mapped[list["Record"]]=relationship(back_populates="user")
class Lesson(Base):
    __tablename__ = 'lessons'
    id:Mapped[int] =mapped_column(primary_key=True)
    name:Mapped[str] =mapped_column(String(100),unique=True)
    record_id:Mapped[list["Record"]]=relationship(back_populates="lesson")

class Record(Base):
    __tablename__ = 'records'
    id:Mapped[int] =mapped_column(primary_key=True)
    user_id:Mapped[int] =mapped_column(ForeignKey('users.id'))
    lessons_id:Mapped[int] =mapped_column(ForeignKey('lessons.id'))
    date:Mapped[datetime] =mapped_column(Date)
    time:Mapped[time] =mapped_column(Time)
    user:Mapped[Users] =relationship(back_populates="records")
    lesson:Mapped[Lesson]=relationship(back_populates="records")
    __table_args__ = (UniqueConstraint('lessons_id',"date","time",name="uq_lesson_date_time"),)