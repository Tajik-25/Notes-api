from fastapi import FastAPI
from database import engine,Base
from routers.auth_route import router as auth_router
from routers.notes_routes import router as notes_router
from routers.user_routes import router as users_router
app = FastAPI()

app.include_router(auth_router)
app.include_router(notes_router)
app.include_router(users_router)
