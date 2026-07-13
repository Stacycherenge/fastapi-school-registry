from models import students,teachers, courses

def create_table():
    students.create_table()
    teachers.create_table()
    courses.create_table()