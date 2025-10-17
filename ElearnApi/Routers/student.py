from fastapi import APIRouter , Depends , HTTPException , status 
from app.database import get_db
from app.schemas import CourseOut
from sqlalchemy.orm import Session
from app.auth import required_role
from app.models import User , Course
from typing import List
user_router = APIRouter(prefix='/student')

# View all the courses

@user_router.get('/course',response_model=List[CourseOut])
def get_all_courses( db:Session = Depends(get_db), current_user: User = Depends(required_role('student'))):

    all_courses = db.query(Course).all()

    if not all_courses:

        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No Courses to show")
  
    return all_courses


# view a single course

@user_router.get('/course/{id}',response_model=CourseOut,status_code=status.HTTP_200_OK)
def get_course(id : int , db : Session = Depends(get_db),current_user : User = Depends(required_role('student'))):

    course = db.query(Course).filter(Course.id==id).first()

    if not  course :
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= f"Course with id: {id} does not exist")
    
    return course

#add course to cart
#remove course from cart
#buy course ( from cart to enrollment)
