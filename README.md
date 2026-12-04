# Aurora Decor

A full-stack e-commerce website selling home decor and furniture, built with Django and PostgreSQL. It has a product catalogue with search and filters, a session-based cart, guest or account checkout, user  authentication, a contact form, dark mode, and Docker support.

> **Demo project.** This site was built for learning. No real orders are taken, no payments are processed, and the contact details are placeholders.

## Features

- Browse products by room, aesthetic and product type, with category pages and breadcrumbs
- Search with live results, suggestions as you type, typo correction ("Did you mean...?"), filters and sorting
- Product pages with related products
- Cart stored in the session: add, change quantity, remove with a confirmation dialogue
- Checkout as a guest or a logged-in customer (pay on delivery), with an order confirmation page
- Sign up and log in with an email address (the email's domain is checked), with inline validation messages
- Contact form whose messages are saved for the shop owner
- Light and dark themes that follow the system setting
- Admin site for managing products, categories (including display order), orders and contact messages

## Tech stack

Python 3.10, Django 5.2, PostgreSQL 16, HTML, CSS and vanilla JavaScript, Docker Compose.

## Project layout

```
assignment-project/
  assets/              CSS, JavaScript and images served as static files
  backend/
    accounts/          sign up, log in, log out, email validation
    assignment_core/   project settings and root URLs
    store/             products, categories, cart, checkout, orders, contact, search
    media/products/    product photos
    manage.py
  Dockerfile
  docker-compose.yml
  requirements.txt
```

## Configuration

Copy `backend/.env.example` to `backend/.env` and fill in your own values. The `.env` file is ignored by Git, so never commit it.

| Variable | Purpose |
|---|---|
| `SECRET_KEY` | Django secret key |
| `DB_NAME`, `DB_USER`, `DB_PASSWORD` | PostgreSQL database and login |
| `DB_HOST` | `localhost` when running locally (Docker sets this itself) |
| `DB_PORT` | `5432` |
| `CHECK_EMAIL_DOMAINS` | `True` checks that an email's domain can receive mail. Set `False` when offline |

To generate a secret key:

```
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

## Run locally

Requires Python 3.10+ and a PostgreSQL server with an empty database matching `DB_NAME`.

1. Create and activate a virtual environment:
   `python -m venv venv`, then `venv\Scripts\activate` (macOS and Linux: `source venv/bin/activate`)
2. Install dependencies: `pip install -r requirements.txt`
3. Create `backend/.env` as described above
4. Move into the backend folder: `cd backend`
5. Create the tables: `python manage.py migrate`
6. Load the products and categories: `python manage.py import_products`
7. (Optional) Create an admin user: `python manage.py createsuperuser`
8. Start the server: `python manage.py runserver`
9. Open http://127.0.0.1:8000/

## Run with Docker

Requires Docker Desktop to be running.

1. Create `backend/.env` as described above
2. From the project root: `docker compose --env-file backend/.env up --build`
   This starts PostgreSQL, applies migrations and imports the products automatically.
3. Open http://localhost:8000/
4. (Optional) Create an admin user:
   `docker compose --env-file backend/.env exec web python manage.py createsuperuser`

Stop the containers with `docker compose --env-file backend/.env down`. Add `-v` to also delete the container database.

Notes:
- Docker uses its own database, separate from any PostgreSQL you run locally.
- The `backend` and `assets` folders are mounted into the container, so code changes appear straight away. Rebuild (`up --build`) only after changing `requirements.txt` or the `Dockerfile`.

## Useful pages

| Page | Address |
|---|---|
| Home | `/` |
| Products | `/products/` |
| Categories | `/categories/` |
| Cart and checkout | `/cart/`, `/checkout/` |
| Contact | `/contact/` |
| Sign up and log in | `/accounts/signup/`, `/accounts/login/` |
| Admin | `/admin/` |

## Limitations

- Pay on delivery only: there is no payment processing, and no emails are sent
- A guest can view their order confirmation only from the browser that placed the order
- Development settings are used (`DEBUG = True`, Django's development server), so it is not production-ready

## Images

Product and category photos come from Unsplash. Source links for the product photos are in `backend/store/data/products.csv`.