from fastapi import APIRouter
from schemas.courses import Course
from repositories.courses import (
   add_course,
   get_courses,
   get_course_by_id,
   update_course,
   delete_course
)

router = APIRouter(prefix="/courses",tags=["course"])

@router.post("")
def register_course(course: Course):
    add_course(course.name, course.course_number, course.trainer, course.course_group, course.status)
    return {
        "message": "Course successfully created",
        "course": course
    }

@router.get("/{id}")  
def course_details(id: int):
    course = get_course_by_id(id)
    return course

@router.put("/{id}")
def edit_course(id: int, course: Course):
    update_course(id, course.name, course.course_number, course.trainer, course.course_group, course.status)
    return {"message": f"Course with ID {id} has been updated"}

@router.delete("/{id}")
def remove_course(id: int):
    delete_course(id)
    return {"message": f"Course with ID {id} has been deleted"}