from sqlmodel import Session
from fastapi import HTTPException
from ...models.user.users import Users

def create_users(db: Session, user: Users):
    if not all([user.usuario_id, user.room_id, user.fecha,
            user.hora_inicio, user.hora_fin, user.estado]):
        raise HTTPException(
            status_code=400,
            detail="Todos los campos son obligatorios y no pueden ser nulos."
            )

    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def get_user(db: Session):
    return db.query(Users).all()

def get_user_by_id(db: Session, user_id:int):
    return db.query(Users).filter(Users.id == user_id).first()

def delete_user_by_id(db: Session, user_id:int):
    user = db.query(Users).filter(Users.id == user_id).first()
    if user:
        db.delete(user)
        db.commit()
    return user

