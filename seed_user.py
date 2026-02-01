from app.db.session import SessionLocal
from app.models.user import User
from app.core.security import hash_password

db = SessionLocal()
user = User(email="admin@example.com", password_hash=hash_password("admin123"))
db.add(user)
db.commit()
db.close()
print("User created")
