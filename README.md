# TaskApp — Backend Portfolio Project (Django + DRF)

Proyecto de gestión de tareas con autenticación, API REST, pruebas, Docker y CI.

## 1) Estructura del proyecto

```text
taskapp-django/
├── .github/
│   └── workflows/
│       └── ci.yml
├── taskapp/
│   ├── core/
│   ├── task/
│   ├── Dockerfile
│   ├── docker-compose.yml
│   ├── .env.example
│   ├── requirements.txt
│   ├── requirements-local.txt
│   ├── requirements-dev.txt
│   └── manage.py
└── README.md
```

## 2) Stack

- Python 3.11+
- Django 4.2
- Django REST Framework
- PostgreSQL (Docker) / SQLite (local)
- Docker + Docker Compose
- GitHub Actions (CI)

## 3) Ejecutar en local (SQLite)

```bash
cd taskapp
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements-local.txt
cp -n .env.example .env
python3 manage.py migrate
python3 manage.py runserver
```

Abrir:
- App: http://127.0.0.1:8000/
- Health: http://127.0.0.1:8000/api/health/

## 4) Ejecutar con Docker + PostgreSQL

```bash
cd taskapp
cp -n .env.example .env
docker compose down -v
docker compose up --build -d
docker compose ps
```

Servicios esperados:
- `taskapp-web` → `0.0.0.0:8000->8000`
- `taskapp-db` → `0.0.0.0:5433->5432`

> Nota: **no correr `docker compose exec web python manage.py migrate`** después de `up`, porque el contenedor web ya ejecuta migraciones al iniciar.

Logs útiles:
```bash
docker compose logs -f web
docker compose logs -f db
```

Apagar:
```bash
docker compose down
```

## 5) Calidad y pruebas

```bash
cd taskapp
source .venv/bin/activate
python3 -m pip install -r requirements-dev.txt
.venv/bin/flake8 .
python3 manage.py check
python3 manage.py test
```

## 6) Endpoints principales

- `GET /api/health/`
- `GET /api/tasks/` (auth)
- `POST /api/tasks/` (auth)
- `GET /api/tasks/<id>/` (solo dueño)
- `PUT/PATCH /api/tasks/<id>/` (solo dueño)
- `DELETE /api/tasks/<id>/` (solo dueño)

## 7) Seguridad

- Variables por entorno (`.env`)
- Aislamiento de datos por usuario autenticado en API
- Hash de contraseñas en `auth_user.password`

## 8) CI

Workflow: `.github/workflows/ci.yml`

En cada push/PR ejecuta:
1. instalación de dependencias
2. lint
3. `manage.py check`
4. tests
