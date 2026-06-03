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
git clone git@github.com:Fedodor/foodgram-project-react.git
cd foodgram-project-react
```

Create `.env` in the project root. Use `.env.example` as a reference.

Create and activate a virtual environment:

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

## Repository description

Recipe platform with subscriptions, favorites, shopping lists and a Django REST API. Backend with DRF, PostgreSQL, Docker, Nginx and React frontend.

## Suggested topics

`python` `django` `django-rest-framework` `postgresql` `docker` `nginx` `react` `rest-api` `djoser` `github-actions` `foodgram`
