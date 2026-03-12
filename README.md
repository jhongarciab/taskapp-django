# TaskApp — Backend Portfolio Project (Django + DRF)

Proyecto de gestión de tareas con autenticación, API REST, pruebas, Docker y CI.

## 1) Estructura del proyecto

```text
taskapp/
├── .github/
│   └── workflows/
│       └── ci.yml
├── taskapp/                    # Código fuente Django
│   ├── core/                   # Configuración Django (settings, urls, wsgi, asgi)
│   ├── task/                   # App principal (modelos, vistas, API, templates, tests)
│   ├── Dockerfile
│   ├── docker-compose.yml
│   ├── .env.example
│   ├── requirements-local.txt
│   ├── requirements-dev.txt
│   └── manage.py
└── README.md
```

## 2) Tecnologías

- Python + Django 4.2
- Django REST Framework
- PostgreSQL (Docker) / SQLite (local rápido)
- Bootstrap (render server-side)
- Flake8 + tests
- Docker + Docker Compose
- GitHub Actions (CI)

## 3) Requirements

En `taskapp/taskapp/`:
- `requirements.txt` → dependencias runtime/base
- `requirements-local.txt` → local (hereda de `requirements.txt`)
- `requirements-dev.txt` → desarrollo (hereda de `requirements.txt` + lint/tools)

## 4) Ejecutar local (rápido con SQLite)

```bash
cd taskapp/taskapp
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-local.txt
cp -n .env.example .env
python manage.py migrate
python manage.py runserver
```

Abrir:
- App: http://127.0.0.1:8000/
- Health API: http://127.0.0.1:8000/api/health/

## 4) Ejecutar con Docker + PostgreSQL

```bash
cd taskapp/taskapp
cp -n .env.example .env
docker compose up --build -d
```

Servicios:
- `taskapp-web` → Django en puerto 8000
- `taskapp-db` → PostgreSQL en puerto 5433 (host)

Migraciones en contenedor:

```bash
docker compose exec web python manage.py migrate
```

## 5) Conexión a DB (DBeaver)

- Host: `127.0.0.1`
- Port: `5433`
- Database: `taskapp`
- User: `postgres`
- Password: `postgres`

Tablas clave:
- `auth_user` (usuarios)
- `task_task` (tareas)

## 6) API principal

- `GET /api/health/`
- `GET /api/tasks/` (auth)
- `POST /api/tasks/` (auth)
- `GET /api/tasks/<id>/` (solo dueño)
- `PUT/PATCH /api/tasks/<id>/` (solo dueño)
- `DELETE /api/tasks/<id>/` (solo dueño)

## 7) Calidad y pruebas

```bash
cd taskapp/taskapp
source .venv/bin/activate
pip install -r requirements-dev.txt
flake8 .
python manage.py check
python manage.py test
```

## 8) Seguridad implementada

- Variables por entorno (`.env`)
- Endpoints de tareas con aislamiento por usuario autenticado
- Validaciones de despliegue con `check --deploy` (modo producción)
- Passwords gestionados por hash de Django (`auth_user.password`)

## 9) CI (GitHub Actions)

Workflow: `.github/workflows/ci.yml`

Ejecuta automáticamente en push/PR:
1. instalación de dependencias
2. lint
3. check Django
4. tests

## 10) Notas

- Si Docker falla por puerto ocupado en DB, revisar que el `5433` esté libre.
- Si no aparecen tablas en DBeaver: correr migraciones y refrescar esquema `public`.
