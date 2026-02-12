import bcrypt

# Password correct-ah-nu check panna
def verify_password(plain_password: str, hashed_password: str):
    # String-ah bytes-ah mathi check pannanum
    return bcrypt.checkpw(
        plain_password.encode('utf-8'), 
        hashed_password.encode('utf-8')
    )

# Puthu password-ah hash-ah matha
def get_password_hash(password: str):
    # Salt generate panni hash pannanum
    pwd_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(pwd_bytes, salt)
    return hashed.decode('utf-8') # String-ah thiruppi anupuvom


import jwt
from datetime import datetime, timedelta

SECRET_KEY = "your-very-secret-key" # Ithu unga secret key
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30 # Token 30 mins-la expire aagidum

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt