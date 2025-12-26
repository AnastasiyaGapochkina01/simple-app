from .db import Base, engine, SessionLocal
from .models import Admin

def init_database():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if db.query(Admin).count() == 0:
            db.add(Admin(username="root", role="superuser"))
            db.add(Admin(username="operator", role="moderator"))
            db.commit()
    finally:
        db.close()

if __name__ == "__main__":
    init_database()