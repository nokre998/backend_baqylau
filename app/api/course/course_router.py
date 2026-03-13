from fastapi import APIRouter
from . import course_api

api_router = APIRouter()

api_router.include_router(
    course_api.router,
    tags = ["course"]
    )
