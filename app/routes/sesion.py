from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import Session, select
from ..models.user.users import UserCreate, Users
from ..models.database.database import get_db
from ..auth.validar_password import hash_password, verify_password
from ..auth.jwt_hand import create_access_token

router = APIRouter(prefix="/auth", tags=["Sesión"])

# ------------------------------
# Registro de usuario
# ------------------------------
@router.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    # Verificar si el usuario ya existe
    existe = db.exec(select(Users).where(Users.email == user.email)).first()
    if existe:
        raise HTTPException(status_code=400, detail="El usuario ya existe")

    # Hashear contraseña
    password_hash = hash_password(user.password)

    # Crear usuario
    new_user = Users(
        nombre=user.nombre,
        email=user.email,
        password=password_hash,
        rol=user.rol
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"msg": "Usuario registrado con éxito", "user_id": new_user.id}


# ------------------------------
# Login de usuario
# ------------------------------
@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.exec(select(Users).where(Users.email == form_data.username)).first()
    if not user or not verify_password(form_data.password, user.password):
        raise HTTPException(status_code=401, detail="Credenciales inválidas")

    # Crear token JWT
    token = create_access_token(data={"sub": str(user.id), "rol": user.rol})
    return {"access_token": token, "token_type": "bearer"}
