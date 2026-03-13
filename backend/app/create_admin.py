# create_admin.py
from .database import SessionLocal
from .crud import create_admin_user

def run():
    db = SessionLocal()
    try:
        username = "admin"
        password = "adminpass"
        create_admin_user(db, username, password)
        print("Created admin admin/adminpass (change this!)")
    finally:
        db.close()

if __name__ == "__main__":
    run()