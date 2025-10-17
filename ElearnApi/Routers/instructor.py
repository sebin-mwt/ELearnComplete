from fastapi import APIRouter, status , Depends , HTTPException , File , UploadFile , Form
from app  import schemas, models
from sqlalchemy.orm import Session
from app.database import get_db 
from app.auth import required_role 
from typing import List , Optional
import os

router = APIRouter(prefix='/instructor')

UPLOAD_DIR = "uploads/images"
os.makedirs(UPLOAD_DIR, exist_ok=True)


# # create a category

# @router.post("/category",status_code=status.HTTP_201_CREATED)
# def create_category(data: schemas.CategoryIn, db:Session = Depends(get_db), current_user : models.User = Depends(required_role('admin'))):

#     exists = db.query(models.Category).filter(models.Category.category_name==data.category_name).first()

#     if exists:

#         raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="Category already exists")

#     new_category = models.Category(category_name = data.category_name) 

#     try :

#         db.add(new_category)
#         db.commit()
#         db.refresh(new_category)

#         return {"success":True,"message":"Category added successfully"}

#     except Exception as e:

#         raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=f"failed to add {e}")


#Create a course

@router.post('/course',status_code=status.HTTP_201_CREATED)
async def create_course(course_name : str = Form(...) ,price : int = Form(...), 
                  course_desc : str = Form(...),course_image: UploadFile = File(...) ,
                  category_id : int = Form(...) , db:Session=Depends(get_db),
                 current_user : models.User = Depends(required_role('instructor'))):

    exists = db.query(models.Course).filter(models.Course.course_name==course_name,models.Course.instructor_id==current_user.id).first()

    if exists:

        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Course already exists")
    
    try :

        image_path = os.path.join(UPLOAD_DIR, course_image.filename)
    
        with open(image_path, "wb") as f:
            f.write(await course_image.read())

        # Store only the relative path in db
        relative_path = f"/{image_path.replace('\\', '/')}"

        new_course = models.Course(
            course_name=course_name,
            price=price,
            course_desc=course_desc,
            course_image=relative_path,
            instructor_id=current_user.id,
            category_id=category_id
        )

        db.add(new_course)
        db.commit()
        db.refresh(new_course)

        return {"success": True, "message": "Course created successfully", "data": new_course}

    except  Exception as e:

        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail= f"Database addition failed,{e}")
    
# get all courses of the current instructor

@router.get("/course",status_code=status.HTTP_200_OK, response_model=List[schemas.CourseOut])
def get_all_courses(db:Session = Depends(get_db), current_user : models.User=Depends(required_role('instructor'))):

    courses= db.query(models.Course).filter(models.Course.instructor_id==current_user.id).all()

    if not courses:

        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No course to show")
    
    return courses

#get details of a particular course

@router.get("/course/{id}",status_code=status.HTTP_200_OK,response_model=schemas.CourseOut)
def get_course(id:int, db : Session= Depends(get_db), current_user : models.User = Depends(required_role('instructor'))):

    course = db.query(models.Course).filter(models.Course.instructor_id==current_user.id , models.Course.id==id).first()

    if not course:

        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Course with id : {id} not found..")
    
    return course
    
# delete course of an instructor

@router.delete('/course/{id}',status_code=status.HTTP_200_OK)
def delete_course(id : int, db : Session= Depends(get_db),current_user : models.User=Depends(required_role('instructor'))):

    course= db.query(models.Course).filter(models.Course.instructor_id==current_user.id, models.Course.id==id).first()

    if not course:

        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Course with id : {id} not found..")
    
    try :

        db.delete(course)
        db.commit()

        return {"message":"User deleted Successfully", "status":True}

    except:

        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Failed to delete course")


#update a course

@router.put("/courses/{id}", response_model=schemas.CourseOut, status_code=status.HTTP_200_OK)
async def update_course(id: int,course_name: Optional[str] = Form(None),price: Optional[int] = Form(None), course_desc: Optional[str] = Form(None),
    category_id: Optional[int] = Form(None), course_image: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db), current_user: models.User = Depends(required_role('instructor'))):
    

    course = db.query(models.Course).filter(models.Course.id == id,models.Course.instructor_id == current_user.id).first()

    if not course:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Course with id {id} not found.")

    if course_name:
        course.course_name = course_name

    if price is not None:
        course.price = price

    if course_desc:
        course.course_desc = course_desc

    if category_id:
        course.category_id = category_id

  
    if course_image:
        
        file_path = os.path.join(UPLOAD_DIR, course_image.filename)
        with open(file_path, "wb") as f:
            f.write(await course_image.read())

        course.course_image = file_path

    try:
        db.commit()
        db.refresh(course)
        return course
    
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Failed to update course")