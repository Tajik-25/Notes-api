## Notes API
A backend notes api built with fastapi,postgresql,jwt authentication,sqlalchemy,alembic and fastapi routers
## Features
- User registration and login
- Jwt authentication
- Protected routes
- Create,read,update,delete Notes
- Postgresql database
- Alembic Migrations
- Router based architecture
## Tech Stacks
- Fastapi
- PostgreSQL
- Alembic
- JWT
- Passlib
## Run project
- pip install -r requirements.txt
- uvicorn main:app --reload
## Alembic
- alembic revision --autogenerate -m "message"
- alembic upgrade head
## API Docs
- http://127.0.0.1:8000/docs
### AUTHOR
- Built by Tajik Tungi