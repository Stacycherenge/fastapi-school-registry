from pydantic import BaseModel
 
class Teacher (BaseModel):
    name: str
    age: int
    subject: str
    country: str
    id_number: int