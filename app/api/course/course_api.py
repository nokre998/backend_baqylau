from fastapi import APIRouter, Depends
from api.course.course_schemas import GetCourse
from data_access.course.course_repository import CourseRepository
from business_logic.course.course_service import CourseService
from sqlalchemy.ext.asyncio import AsyncSession
from data_access.db.session import get_db


router = APIRouter()

def get_users_service(db: AsyncSession = Depends(get_db)) -> CourseService:
    repo = CourseRepository(db)
    return CourseService(repo)


@router.get("/", response_model=list[GetCourse])
async def get_course(
    service: CourseService = Depends(get_users_service),
):
    return await service.get_by_id()
