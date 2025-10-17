from passlib.context import CryptContext
from datetime import datetime , timedelta , timezone
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError ,jwt
from fastapi import Depends, HTTPException , status
from .models import User
from .database import get_db

SECRET_KEY="d2cba0ed1eb59922c645c46f1a04c00034cd4ed7g4"
ALGORITHM="HS256"
EXPIRY_MINUTES= 30

pwd_context= CryptContext(schemes=["bcrypt"] ,deprecated="auto")
token_dependency= OAuth2PasswordBearer(tokenUrl='login')


def hash_password(password: str):

    return pwd_context.hash(password)

    
def authenticate_password( raw_password : str, hashed_password : str):

    return pwd_context.verify(raw_password,hashed_password)


def create_access_token(data : dict):

    to_encode = data.copy()

    expiry= datetime.now(timezone.utc) + timedelta(minutes=EXPIRY_MINUTES)

    to_encode.update({"exp":expiry})

    return jwt.encode(to_encode, SECRET_KEY , algorithm=ALGORITHM)

def get_current_user(token : str = Depends(token_dependency), db:Session=Depends(get_db)):

    credentials_exception = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",headers={"WWW-Authenticate": "Bearer"})

    try :

        payload = jwt.decode(token, SECRET_KEY,algorithms=ALGORITHM)

        email = payload.get('sub')

        role = payload.get('role')

        if email is None:

            raise credentials_exception
        
    except JWTError:

        raise credentials_exception
    
    user = db.query(User).filter(User.email==email).first()

    if user is None:

        raise credentials_exception
    
    return user

def required_role(role : str):

    def role_checker(current_user: User =Depends(get_current_user) ):

        if (current_user.role != role):

            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, 
                                detail=f"Unauthorized, access denied. only {role} users are allowded ")

        return current_user
 
    return role_checker