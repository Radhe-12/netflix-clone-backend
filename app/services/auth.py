from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.models.user import User
from app.core.security import verify_password, create_access_token

def authenticate_user(email: str, password: str):
    db: Session = SessionLocal()
    user = db.query(User).filter(User.email == email).first()
    db.close()

    if not user:
        return None
    if not verify_password(password, user.password_hash):
        return None
    return create_access_token({"sub": email})

