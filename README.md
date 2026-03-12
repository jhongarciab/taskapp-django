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

## 3) Ejecutar local (rápido con SQLite)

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
- `taskapp-web` 
- `taskapp-db`

Migraciones en contenedor:

```bash
docker compose exec web python manage.py migrate
```

## 5) Calidad y pruebas

```bash
cd taskapp/taskapp
source .venv/bin/activate
pip install -r requirements-dev.txt
flake8 .
python manage.py check
python manage.py test
```

## 6) Seguridad implementada

- Variables por entorno (`.env`)
- Endpoints de tareas con aislamiento por usuario autenticado
- Validaciones de despliegue con `check --deploy` (modo producción)
- Passwords gestionados por hash de Django (`auth_user.password`)

## 7) CI

Workflow: `.github/workflows/ci.yml`

Ejecuta automáticamente en push/PR:
1. instalación de dependencias
2. lint
3. check Django
4. tests
