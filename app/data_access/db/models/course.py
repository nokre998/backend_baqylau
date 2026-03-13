from typing import List

from sqlalchemy.orm import Mapped, mapped_column, relationship

from data_access.db.base import Base

class Course(Base):
    __tablename__="courses"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column()
    credits: Mapped[int] = mapped_column()
    department: Mapped[str] = mapped_column()

    student: Mapped[List["Student"]]= relationship("Student",back_populates="course")
