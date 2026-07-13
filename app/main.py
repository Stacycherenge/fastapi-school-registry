from fastapi import FastAPI
from models import create_table
from routers import students, teachers,courses

app = FastAPI()
create_table()


app.include_router(students.router)
app.include_router(teachers.router)
app.include_router(courses.router)

