# Foodgram

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=flat-square&logo=django&logoColor=white)
![Django REST Framework](https://img.shields.io/badge/Django%20REST%20Framework-A30000?style=flat-square)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![React](https://img.shields.io/badge/React-087EA4?style=flat-square&logo=react&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-1767B8?style=flat-square&logo=docker&logoColor=white)

Foodgram is a recipe platform where users can publish recipes, follow authors, save favorites and generate a shopping list from selected recipes.

This was one of my larger Django REST Framework projects. It combines backend API development, relational data models, authentication, Docker-based deployment and a React frontend.

## Main features

- User registration and authentication
- Recipe publication with ingredients, tags, image and cooking time
- Author subscriptions
- Favorite recipes
- Shopping cart
- Downloadable shopping list
- REST API with documentation
- Admin panel for content management
- Docker and Nginx deployment setup

## Tech stack

| Area | Tools |
| --- | --- |
| Backend | Python, Django, Django REST Framework |
| Auth | Djoser, token-based authentication |
| Database | PostgreSQL |
| Frontend | React, JavaScript, CSS |
| Infrastructure | Docker, Docker Compose, Nginx |
| CI/CD | GitHub Actions |

## Local setup

```bash
git clone https://github.com/Fedodor/foodgram-project-react.git
cd foodgram-project-react
```

Create `.env` in the project root. Use `.env.example` as a reference.

Use Python 3.12 and PostgreSQL 16. Export the database variables in your shell when running outside Docker. Set `DB_HOST` to `127.0.0.1` for a local PostgreSQL server or `db` inside Compose.

```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate   # Windows
```

Install backend dependencies:

```bash
python -m pip install --upgrade pip
pip install -r backend/requirements.txt
```

Apply migrations:

```bash
cd backend
python manage.py migrate
```

Run the backend locally:

```bash
python manage.py runserver
```

## Frontend

Use Node.js 24 and npm. From the repository root, run

```bash
cd frontend
npm ci
npm test
npm run build
npm start
```

The development server listens on port 3000 and proxies API and media requests to `127.0.0.1:8000`. Production builds go to `frontend/build`.

## Verify the API

From `backend/`, run `python manage.py test -v 2` against a development PostgreSQL instance. The database user needs permission to create a test database. Tests cover recipe ownership, anonymous access and per-user shopping list totals.

For example, adding two recipes containing 2 g and 3 g of salt must produce one 5 g line. Ordering the grouped query by ingredient and unit prevents the default recipe ordering from splitting the total.

Pushes and pull requests to `master` run the checks. To publish images and deploy, run **Foodgram workflow** on `master` with **deploy** checked. That path requires the Docker Hub, SSH and Telegram secrets.

## Upgrade an existing PostgreSQL 13 installation

**Before the next deployment**, migrate the database to PostgreSQL 16. Django 5.2 requires PostgreSQL 14 or newer. PostgreSQL 16 cannot use the old 13 data directory.

1. Schedule downtime and stop application writes. With the old database still running, make a verified backup and keep a copy off the host. For a production Compose installation, create a custom-format dump with
   ```bash
   docker compose -f docker-compose.production.yml exec -T db sh -c 'pg_dump -Fc -U "$POSTGRES_USER" "$POSTGRES_DB"' > foodgram.dump
   ```
2. Restore the dump into an empty PostgreSQL 16 database on a **new volume** using `pg_restore --exit-on-error --no-owner` as the application database owner. Verify the restore, including user and recipe counts. Keep the original volume and media files for rollback.
3. Set `PG_DATA_VOLUME` in the project `.env` to the exact name of the restored PostgreSQL 16 volume. Confirm the name with `docker volume inspect` before starting the updated services. Run Django migrations, check sign-in and recipe access, then resume traffic. Keep the previous application images available until validation is complete.

## Run with Docker

From the project root:

```bash
docker compose up --build
```

Then create a superuser:

```bash
docker compose exec backend python manage.py createsuperuser
```

## Useful endpoints

- API: `/api/`
- API docs: `/api/docs/`
- Admin panel: `/admin/`

## What I learned

- Designing REST API endpoints around real user actions
- Working with nested serializers and relational models
- Deploying Django with Docker, PostgreSQL and Nginx
- Keeping backend and frontend parts connected through a documented API
- Configuring a basic CI/CD workflow
