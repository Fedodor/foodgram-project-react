# Foodgram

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

Use Python 3.10 for the pinned Django stack. Export the database variables in your shell when running outside Docker.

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

## Verify the API

From `backend/`, run `python manage.py test -v 2` against a development PostgreSQL instance. The database user needs permission to create a test database. Tests cover recipe ownership, anonymous access and per-user shopping list totals.

For example, adding two recipes containing 2 g and 3 g of salt must produce one 5 g line. Ordering the grouped query by ingredient and unit prevents the default recipe ordering from splitting the total.

Pushes and pull requests to `master` run the checks. To publish images and deploy, run **Foodgram workflow** on `master` with **deploy** checked. That path requires the Docker Hub, SSH and Telegram secrets.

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
