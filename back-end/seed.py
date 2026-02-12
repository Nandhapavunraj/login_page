from app.db.session import SessionLocal, engine # engine-ah import pannunga
from app.db.base_class import Base # Base-ah import pannunga
from app.models.user import User
from app.core.security import get_password_hash

# Ithu thaan database-la table-ah create pannum
Base.metadata.create_all(bind=engine)

def create_user():
    db = SessionLocal()
    # Pathaya... ippo user-ah add panrom
    test_user = User(
        email="test@gmail.com",
        hashed_password=get_password_hash("password123"),
        is_active=True
    )
    db.add(test_user)
    db.commit()
    db.close()
    print("User Created!")

if __name__ == "__main__":
    create_user()