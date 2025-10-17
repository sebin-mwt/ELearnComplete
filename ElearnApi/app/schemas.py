from pydantic import BaseModel , EmailStr 
from datetime import datetime , date
from enum import Enum as PyEnum
from typing import Optional

class UserOptions(str, PyEnum):
    admin = "admin"
    student = "student"
    instructor = "instructor"


class Usercreate(BaseModel):

    name : str

    phone : str 

    password : str

    email : str

    dob : date

    role : Optional[UserOptions] = UserOptions.student 

class UserOut(BaseModel):

    id : int

    created_at : datetime

    name : str

    email : EmailStr

    dob : date

    class Config:

        from_attributes= True

class UserLogin(BaseModel):

    email : str

    password : str


class CourseCreate(BaseModel):

    course_name : str

    price : int

    course_desc : str

    course_image : str

    category_id : int


class CourseOut(CourseCreate):

    id : int 

    instructor_id : int

    class Config:
        
        from_attributes = True
    
class CategoryIn(BaseModel):

    category_name : str
    