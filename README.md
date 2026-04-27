# FASTAPI_Login Service with JWT

This project is a learning-oriented FastAPI authentication service.
It supports user registration, login with JWT token issuance (stateless approach), token verification,
and basic account update/delete operations.

## Tech Stack and Dependencies

- Language: Python 3.14
- API framework: FastAPI
- ASGI server: Uvicorn
- Data layer: SQLModel + SQLAlchemy
- Database: SQLite (`FASTAPI_auth_jwt_service/database/database.db`)
- Auth protocol helper: OAuth2 password flow (`OAuth2PasswordRequestForm`)
- Password hashing: pwdlib
- Environment variables: python-dotenv

Optional local tools used during development:

- Thunder Client (VS Code) for API testing
- `curl` for quick endpoint checks

Dependency file:

- `requirements.txt` is included at project root.
- It was generated from the active virtual environment using `pip freeze`.
- Install all dependencies with: `pip install -r requirements.txt`.

Environment setup:

- Run `./setup_env.sh` from the repository root to create `FASTAPI_auth_jwt_service/.env` after cloning.
- This file contains your JWT secret key, algorithm, and token expiry minutes.
- `FASTAPI_auth_jwt_service/.env` is ignored by Git and should never be committed.

## 1. Project Goal

Build and understand a modular backend with:

- FastAPI routers (HTTP layer)
- Service layer (business logic)
- Security layer (password hashing + JWT)
- SQLModel + SQLite persistence

## 2. Architecture (Current File Layout)

Main package: `database/`

- `main.py`
  - Application entrypoint for the auth API.
  - Creates app, runs startup table creation, and mounts routers.

- `core/`
  - `config.py`: FastAPI metadata (title, tags, docs descriptions).
  - `connection.py`: SQLModel engine/session dependency and startup schema setup.
  - `settings.py`: environment variables and JWT settings.

- `api/routers/`
  - `login.py`: `/auth/login` and `/auth/verify`
  - `register.py`: `/register`
  - `account_control.py`: `/account/{user_id}` patch/delete endpoints

- `services/`
  - `auth_service.py`: login/authentication logic.
  - `register_service.py`: registration logic.
  - `account_service.py`: account update/delete logic.

- `security/`
  - `password.py`: password hash + verify helpers.
  - `jwt.py`: create and verify JWT access tokens.

- `models.py`
  - SQLModel table definitions (`Users`).

- `schemas.py`
  - Request/response Pydantic schemas.

- `.env`
  - Secret key and JWT settings.

- `FASTAPI_auth_jwt_service/database/database.db`
  - SQLite data file.

## 3. High-Level Request Flow

### Register flow

1. Client sends `POST /register` with JSON body (`email`, `password`).
2. Router forwards to register service.
3. Service checks if email already exists.
4. Password is hashed.
5. User row is created in SQLite.
6. Public user data is returned.

### Login flow

1. Client sends `POST /auth/login` with `form` body:
   - `username` (used as email)
   - `password`
2. Router forwards to auth service.
3. Service validates email/password.
4. JWT token is created with user email in `sub` claim and expiration in `exp`.
5. Access token is returned.

### Verify token flow

1. Client sends `GET /auth/verify` with header:
   - `Authorization: Bearer <token>`
2. Router extracts bearer token via OAuth2 dependency.
3. Security JWT helper verifies signature + expiration.
4. Endpoint returns token validity and email from payload.

## 4. Data Model + Schemas

### Users table

- `id` (primary key)
- `email` (indexed)
- `password` (hashed)
- `access_token` (optional, prepared for future session control/logout strategy)

### Key schemas

- `UsersCreateDelete`: register/delete input
- `UsersUpdate`: patch account input
- `UserAuthentication`: internal auth model
- `Token`: login response
- `TokenVerification`: verify response

## 5. Security Decisions

- Passwords are never stored in plain text.
- JWT tokens are signed using env-based secret.
- Verification currently validates token cryptographically (stateless approach).
- The project is ready to evolve to DB-backed token revocation/logout later.

## 6. How to Run and Deactivate

From project root:

```bash
cd "/Users/amireid/Desktop/NEST"
python3 -m venv fastapi_env
source fastapi_env/bin/activate
pip install -r requirements.txt
./setup_env.sh
uvicorn FASTAPI_auth_jwt_service.main:app --reload --port 9000
```

Docs:

- Swagger: `http://127.0.0.1:9000/docs`
- ReDoc: `http://127.0.0.1:9000/redoc`

Important:

- Run the server from the repository root.
- Use `FASTAPI_auth_jwt_service.main:app` for this auth project.
- The old root-level `main.py` is a separate learning app and should not be used here.

To deactivate:

```bash
deactivate
```

To fully exit the project session:

1. Stop running server with `Ctrl + C`.
2. Deactivate virtual environment with `deactivate`.
3. Close terminal/editor when done.

## 7. How to Test Quickly

### Register

`POST http://127.0.0.1:9000/register`

Body (JSON):

```json
{
  "email": "ar.amir.eid@gmail.com",
  "password": "123456789"
}
```

### Login

`POST http://127.0.0.1:9000/auth/login`

Body type: `form`

- `username`: `ar.amir.eid@gmail.com`
- `password`: `123456789`

### Verify

`GET http://127.0.0.1:9000/auth/verify`

Header:

- `Authorization: Bearer <access_token>`

## 8. Suggested Next Steps

To continue improving this learning project:

1. Add logout endpoint and token invalidation strategy.
2. Add `get_current_user` dependency to protect account routes by JWT.
3. Add tests for register/login/verify/account endpoints.
4. Replace automatic schema changes in app startup (like ALTER TABLE in code) with Alembic migration files, so database updates are versioned, explicit, and safer to apply.

Example workflow:

- `alembic revision -m "add access_token to users"`
- `alembic upgrade head`
