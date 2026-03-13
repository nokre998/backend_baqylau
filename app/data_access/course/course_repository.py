from data_access.db.models.course import Course
from sqlalchemy import select
from api.course.course_schemas import GetCourse 
from sqlalchemy.ext.asyncio import AsyncSession

class CourseRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, course_id:GetCourse)-> Course: 
        result = await self.db.execute(
            select(Course).where(Course.id==course_id )
            )
        return result.scalar_one_or_none()
