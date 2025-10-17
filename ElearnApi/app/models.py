from .database import Base
from sqlalchemy import String, Column , Integer , DateTime,Text , func, ForeignKey , Date , Enum
from sqlalchemy.orm import relationship
from enum import Enum as PyEnum

class UserOptions(str,PyEnum):

    admin = "admin"
    student = "student"
    instructor = "instructor"

class User(Base):

    __tablename__="users"

    id = Column(Integer,autoincrement=True,primary_key=True)

    name = Column(String ,unique=True, nullable=False)

    password = Column(String,nullable=False)

    email = Column(String,unique=True, nullable=False)

    phone = Column(String)

    dob = Column(Date)

    role = Column(Enum(UserOptions) , default=UserOptions.student)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # relations
    instructor_profile = relationship("InstructorProfile" , back_populates="user" , uselist=False)

    courses = relationship("Course",back_populates="instructor")

class InstructorProfile(Base):

    __tablename__ = "instructor_profiles"

    id = Column(Integer,primary_key=True, autoincrement=True)

    user_id = Column(Integer, ForeignKey("users.id") ,unique=True, nullable=False)

    specialization = Column(String)

    profile_img = Column(String)  

    fbook = Column(String)

    insta = Column(String)

    # relations

    user = relationship("User", back_populates="instructor_profile")


class Category(Base):

    __tablename__ = "categories"

    id = Column(Integer,primary_key=True,autoincrement=True)

    category_name = Column(String,nullable=False)

    # relations 

    courses = relationship("Course", back_populates="category")

class Course(Base):

    __tablename__ = "courses"

    id = Column(Integer, autoincrement=True, primary_key=True)

    course_name = Column(String,nullable=False)

    price = Column(Integer)

    course_desc = Column(Text)

    course_image = Column(String)

    instructor_id = Column(Integer, ForeignKey("users.id"),nullable=False)

    category_id = Column(Integer,ForeignKey("categories.id"),nullable=False)

    created_at=Column(DateTime(timezone=True),server_default=func.now())

    #relations

    instructor = relationship("User", back_populates="courses")

    category = relationship("Category",back_populates="courses")
