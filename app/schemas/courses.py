from pydantic import BaseModel

class Course (BaseModel):
    name: str
    course_number: int
    trainer: str
    course_group: int
    status: str