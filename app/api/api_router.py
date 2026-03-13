from fastapi import APIRouter
from api.course.course_router import api_router as course_router
from api.student.student_router import api_router as student_router

api_router =  APIRouter()

api_router.include_router(
    course_router,
    prefix="/api"
)

api_router.include_router(
    student_router,
    prefix="/api"
)

