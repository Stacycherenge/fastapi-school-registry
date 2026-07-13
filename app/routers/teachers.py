from fastapi import APIRouter
from schemas.teachers import Teacher
from repositories.teachers import (
   add_teacher,
   get_teachers,
   get_teacher_by_id,
   update_teacher,
   delete_teacher,
)

router = APIRouter(prefix="/teachers", tags=["teachers"])


@router.get("")
def get_all_teachers():
    teachers = get_teachers()
    return teachers

@router.post("")
def register_teacher(teacher: Teacher):
    add_teacher(teacher.name, teacher.age, teacher.subject, teacher.country, teacher.id_number)
    return {
        "message": "Teacher successfully registered",
        "teacher": teacher
    }

@router.get("/{id}")  
def teacher_details(id: int):
    teacher = get_teacher_by_id(id)
    return teacher


@router.put("/{id}")
def teacher(id: int, teacher: Teacher):
    update_student(id,teacher.name, teacher.age, teacher.subject, teacher.country, teacher.id_number)
    return {"message": f"Teacher with ID {id} has been updated"}


@router.delete("/{id}")
def remove_teacher(id: int):
    delete_teacher(id)
    return {"message": f"Teacher with ID {id} has been deleted"}
