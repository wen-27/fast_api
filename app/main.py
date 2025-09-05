from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import users, reservation, rooms, sesion
from .models.database.database import create_db_and_tables

app = FastAPI()

# Configuración CORS
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Crear DB y tablas al iniciar
@app.on_event("startup")
def on_startup():
    create_db_and_tables()

# Montar routers
app.include_router(users.router, prefix="/users", tags=["Usuarios"])
app.include_router(reservation.router, prefix="/reservation", tags=["Reservas"])
app.include_router(rooms.router, prefix="/rooms", tags=["Salas"])
app.include_router(sesion.router, prefix="/auth", tags=["Sesión"])
app.include_router(sesion.router)  # Ya tiene prefix /auth


# Health check
@app.get("/")
def health_check():
    return {"status": "ok"}


