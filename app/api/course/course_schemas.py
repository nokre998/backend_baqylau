from pydantic import BaseModel

class GetCourse(BaseModel):
    id: int
    title: str
    credits: int
    department: str

    class Config:
        from_attributes = True

    