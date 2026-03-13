from typing import List

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from data_access.db.base import Base

class Student(Base):
    __tablename__="students"
    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column()
    last_name: Mapped[str] = mapped_column()
    enrollment_year: Mapped[str] = mapped_column()
    course_id: Mapped[str] = mapped_column(ForeignKey("courses.id"), nullable=True)

    course: Mapped[List["Course"]] = relationship("Course", back_populates="student")
    