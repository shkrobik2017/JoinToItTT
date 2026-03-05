## Event Management REST API

A Django-based REST API for managing events such as conferences and meetups.  
Users can create, view, update, and delete events, as well as register for them.

### Features

- **Event management**: CRUD operations for events (`title`, `description`, `date`, `location`, `organizer`).
- **User authentication**: Authenticated access to event and registration endpoints.
- **Event registration**: Users can register for events; registrations are stored explicitly.
- **Event filtering/search**: Filter events by title, location, creation date range, and participants.
- **Email notifications**: Sends an email notification to the organizer when a new event is created.
- **Docker support**: Dockerfile and `docker-compose` to run the application in containers.
- **API documentation**: Can be provided by standard tools like drf-spectacular or drf-yasg (configure as needed).

### Technology Stack

- **Backend**: Django, Django REST Framework
- **Database**: (Configure via `DATABASES` in `config/settings.py`; commonly PostgreSQL or SQLite)
- **Auth**: Django authentication (with a custom user model in `users` app)
- **Containerization**: Docker, docker-compose

### Project Structure

- **`config/`**: Django project configuration (settings, URLs, WSGI/ASGI).
- **`events/`**: Event domain (models, views, filters, serializers, permissions, signals).
- **`registrations/`**: Event registrations (link between users and events).
- **`users/`**: User model, serializers, views, and management commands.
- **`manage.py`**: Django management script.

### Core Models

- **Event** (`events.models.Event`)
  - `title`: short title of the event.
  - `description`: detailed description.
  - `date`: date and time of the event.
  - `location`: physical or virtual location.
  - `organizer`: foreign key to the user who created the event.
  - `participants`: many-to-many relation to users via `EventRegistration`.
  - `created_at`: timestamp of creation.

- **EventRegistration** (`registrations.models.EventRegistration`)
  - `user`: the user who registered.
  - `event`: the event for which the user registered.
  - `created_at`: timestamp of registration.
  - Unique constraint on (`user`, `event`) to prevent duplicate registrations.

### Authentication

The API is protected and generally requires an authenticated user.  
Depending on your configuration, this can be session-based or token-based authentication (e.g. JWT).

Typical pattern:

1. **Register** or create a user (via Django admin or a registration endpoint).
2. **Obtain credentials / token**.
3. Send authenticated requests to the API endpoints.

### API Overview

> Exact URLs may depend on the root `config/urls.py` configuration.

- **Events**
  - `GET /events/` – list events.
  - `POST /events/` – create a new event (authenticated).
  - `GET /events/{id}/` – retrieve a single event.
  - `PUT/PATCH /events/{id}/` – update an event (typically organizer or admin).
  - `DELETE /events/{id}/` – delete an event.
  - `GET /events/me/` – list events the current user is registered for.

- **Event Filtering**
  - `GET /events/?title=<str>` – filter by title (case-insensitive contains).
  - `GET /events/?location=<str>` – filter by location (case-insensitive contains).
  - `GET /events/?created_after=YYYY-MM-DD` – events created on or after a date.
  - `GET /events/?created_before=YYYY-MM-DD` – events created on or before a date.
  - `GET /events/?participants=<user_id>` – events with a given participant (admin only).

- **Registrations**
  - `GET /registrations/` – list registrations (admin only).
  - `POST /registrations/` – create a registration for the current user.
  - `GET /registrations/{id}/` – retrieve a single registration.
  - `DELETE /registrations/{id}/` – cancel a registration.

### Email Notifications

When a new `Event` is created, a post-save signal triggers an email to the organizer:

- Subject: *"Event created successfully"*  
- Message: includes the event title.

You must configure email settings (e.g. SMTP backend) in `config/settings.py` for this to work in production.

### Running the Project

#### 1. Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

#### 2. Install dependencies

```bash
pip install -r requirements.txt
```

#### 6. Run the development server using Docker + Docker Compose

```bash
docker-compose up --build
```

The API will be available at `http://localhost:8000/`.
API Documentation at `http://localhost:8000/docs`

### API Documentation

This project is compatible with common Django REST documentation tools such as:

- `drf-spectacular`
- `drf-yasg`

You can integrate one of these to expose interactive API docs (e.g. at `/schema/`, `/swagger/`, or `/redoc/`), depending on your configuration.

### Bonus Features Implemented

- **Advanced event search/filtering** via `EventFilter` (title, location, date range, participants).
- **Email notifications** sent to the organizer when a new event is created.


