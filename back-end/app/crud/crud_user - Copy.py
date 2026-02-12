from app.models.user import User
from sqlalchemy.orm import Session

# Email-ah kudutha database-la irunthu antha user details-ah eduthu tharum
def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()