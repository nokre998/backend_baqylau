from fastapi import HTTPException, status
from data_access.course.course_repository import CourseRepository


class CourseService:
    def __init__(self, repo: CourseRepository):
        self.repo = repo

    async def get_by_id(self, course_id: int):
            course = await self.repo.get_by_id(course_id)
            if not course:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                )
            return course
    