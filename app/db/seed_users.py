from app.db.session import SessionLocal
from app.models.user import User
from app.core.security import hash_password

def seed_users():
    db = SessionLocal()
    if not db.query(User).filter(User.email == "admin@example.com").first():
        user = User(
            email="admin@example.com",
            password_hash=hash_password("admin123")
        )
        db.add(user)
        db.commit()
        print("Admin user created")
    db.close()
