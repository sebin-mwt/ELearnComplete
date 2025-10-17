from fastapi import FastAPI , HTTPException, status , Depends
from fastapi.middleware.cors import CORSMiddleware
from .schemas import Usercreate, UserOut, UserLogin,CategoryIn
from . import models ,crud , auth
from .database import engine , get_db
from sqlalchemy.orm import Session
from sqlalchemy import or_
from .models import User
from Routers import instructor,student
models.Base.metadata.create_all(bind=engine)

app=FastAPI()
app.include_router(instructor.router)
app.include_router(student.router)

origins = [
    "http://localhost:5173",   # Vite dev server
    "http://127.0.0.1:5173",  
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,          # list of allowed origins
    allow_credentials=True,
    allow_methods=["*"],            # allow all HTTP methods (GET, POST ..)
    allow_headers=["*"],            # allow all headers 
)

@app.post('/register',status_code=status.HTTP_201_CREATED)
def create_user(data : Usercreate, db:Session = Depends(get_db)):

    exists = db.query(models.User).filter(or_(User.name==data.name,User.email==data.email, User.phone==data.phone)).first()
    
    if exists:

        raise HTTPException(status_code=409, detail="User already exists")
    
    hashed_password=auth.hash_password(data.password)

    user_data= models.User(
        name = data.name,
        password= hashed_password,
        dob= data.dob,
        email = data.email,
        phone = data.phone,
        role=data.role
    )

    try :

        db.add(user_data)
        db.commit()
        db.refresh(user_data)
        return {"success": True, "message": "User registered successfully"}
    
    except Exception as e:

        print(f"Database write error: {e}") 
       
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Failed to register user due to a server error.")
    

@app.post('/login',status_code=status.HTTP_202_ACCEPTED)
def user_login(data : UserLogin , db : Session = Depends(get_db)):

    user = db.query(User).filter(User.email==data.email).first()

    if not user:

        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    if not user or not auth.authenticate_password(data.password,user.password):

        raise HTTPException(status_code=status.HTTP_406_NOT_ACCEPTABLE,detail="Incorrect password or username..")


    access_token = auth.create_access_token(data={"sub":user.email ,"role":user.role})

    return {"access_token":access_token ,"token_type":"bearer"}


    # return {"success":True,
    #         "message" : "Login Successfull"
    #         }


# create a category

@app.post("/category",status_code=status.HTTP_201_CREATED)
def create_category(data: CategoryIn, db:Session = Depends(get_db), current_user : models.User = Depends(auth.required_role('admin'))):

    exists = db.query(models.Category).filter(models.Category.category_name==data.category_name).first()

    if exists:

        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="Category already exists")

    new_category = models.Category(category_name = data.category_name) 

    try :

        db.add(new_category)
        db.commit()
        db.refresh(new_category)

        return {"success":True,"message":"Category added successfully"}

    except Exception as e:

        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=f"failed to add {e}")
