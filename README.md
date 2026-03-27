# Online Shop

A online-shop backend providing REST API for products, cart, users and checkout.

## Tech stack
- Python 3.13
- Django 6.0
- Django REST Framework
- MySQL
- Docker and Docker Compose

## Prerequisites
- Docker and Docker Compose installed
- A .env with your database credentials and secrets:
    ```
    DJANGO_SECRET_KEY=
    DJANGO_ALLOWED_HOST=
    DATABASE_NAME=
    DATABASE_USERNAME=
    DATABASE_PASSWORD=
    DATABASE_HOST=
    DATABASE_PORT=
    DEBUG=
    ```

## Quick start
1. Clone the repository:
   ```
   git clone <github link here>
   cd online-shop
   ```

2. Build the service:
   ```
   docker compose up --build
   ```

3. Stop the service:
   ```
   docker compose down --remove-orphans
   ```