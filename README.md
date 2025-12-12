# Organization Management Service (Wedding Company) - Backend Intern Assignment

This repository is a complete implementation (reference) of the Organization Management Service required by the assignment.
It uses **FastAPI** + **pymongo (MongoDB)** and implements:

- Create Organization (`POST /org/create`)
- Get Organization by Name (`GET /org/get`)
- Update Organization (`PUT /org/update`)
- Delete Organization (`DELETE /org/delete`)
- Admin Login (`POST /admin/login`)

Security:
- Passwords hashed with bcrypt (via passlib)
- JWT authentication using `python-jose`

Included:
- Dockerfile and docker-compose.yml (FastAPI + MongoDB)
- Requirements file
- Example curl commands
- High-level architecture diagram (simple PNG)
- Modular, class-based service structure

## Quick start (local, with Docker Compose)

1. Create a `.env` file (example below), or set environment variables:
```
MONGO_URI=mongodb://mongo:27017
MASTER_DB=master_db
JWT_SECRET=replace_this_with_a_secure_random_secret
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

2. Run:
```
docker-compose up --build
```

The API will be available at `http://localhost:8000` and OpenAPI docs at `http://localhost:8000/docs`.

## Local (without Docker)
1. Install Python 3.10+ and create a virtualenv.
2. Install dependencies:
```
pip install -r requirements.txt
```
3. Run MongoDB locally or update `MONGO_URI` in environment.
4. Run:
```
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Example requests

Create organization:
```
curl -X POST "http://localhost:8000/org/create" -H "Content-Type: application/json" -d '{"organization_name":"acme","email":"admin@acme.com","password":"P@ssw0rd"}'
```

Admin login:
```
curl -X POST "http://localhost:8000/admin/login" -H "Content-Type: application/json" -d '{"email":"admin@acme.com","password":"P@ssw0rd"}'
```

Get organization:
```
curl "http://localhost:8000/org/get?organization_name=acme"
```

Delete organization (authorized):
```
curl -X DELETE "http://localhost:8000/org/delete" -H "Content-Type: application/json" -H "Authorization: Bearer <token>" -d '{"organization_name":"acme"}'
```

## Notes & design choices
- Master DB (collection `organizations` and `users`) holds global metadata and admin credentials.
- Each organization gets a collection named `org_<organization_name>`.
- Passwords are stored hashed using bcrypt.
- JWT tokens contain `sub` (user id) and `org_id` claims.

See `diagrams/architecture.png` for a simple architecture diagram.

