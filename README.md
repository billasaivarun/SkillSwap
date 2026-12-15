# SkillSwap

A peer-to-peer skill exchange platform built with Django. Users list skills they can teach and skills they want to learn, then connect, message, and schedule video sessions with each other — no money involved, just knowledge.

---

## Features

- **Profiles** — bio, location, profile picture, teach skills, learn skills
- **Network** — browse and search other users by name, skill, or bio
- **Messaging** — real-time-style chat between matched users
- **Exchange scheduling** — request a session with a date, time, and duration; auto-generates a Jit.si video link on acceptance
- **Notifications** — in-app bell for exchange requests, acceptances, and rejections
- **Password reset** — full email-based reset flow
- **Validation** — email uniqueness, skill name minimum length, case-insensitive duplicate prevention

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Django 5.2 |
| Database | SQLite (dev) / PostgreSQL (prod) |
| Static files | Whitenoise |
| Image uploads | Pillow |
| Deployment | Gunicorn + any WSGI host |

---

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/skillswap.git
cd skillswap
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create your `.env` file

Copy `.env.example` to `.env` and fill in the values:

```bash
cp .env.example .env
```

The only required variable for local development is `DJANGO_SECRET_KEY`. Everything else has a sensible default.

### 5. Apply migrations

```bash
python manage.py migrate
```

### 6. Create a superuser (optional — for the admin panel)

```bash
python manage.py createsuperuser
```

### 7. Run the development server

```bash
python manage.py runserver
```

Open **http://127.0.0.1:8000/** in your browser.

---

## Environment Variables

| Variable | Required | Default | Description |
|---|---|---|---|
| `DJANGO_SECRET_KEY` | **Yes** | — | Django secret key. Generate one at [djecrety.ir](https://djecrety.ir) |
| `DEBUG` | No | `True` | Set to `False` in production |
| `ALLOWED_HOSTS` | No | `localhost,127.0.0.1` | Comma-separated list of allowed hostnames |
| `DATABASE_URL` | No | SQLite | Full database URL e.g. `postgres://user:pass@host/db` |
| `EMAIL_HOST` | No | `smtp.gmail.com` | SMTP host (only used when `DEBUG=False`) |
| `EMAIL_PORT` | No | `587` | SMTP port |
| `EMAIL_HOST_USER` | No | — | SMTP username / Gmail address |
| `EMAIL_HOST_PASSWORD` | No | — | SMTP password or app password |
| `DEFAULT_FROM_EMAIL` | No | Same as `EMAIL_HOST_USER` | From address on outgoing emails |
| `CSRF_TRUSTED_ORIGINS` | No | — | Comma-separated origins e.g. `https://skillswap.example.com` |

> **Password reset emails in development** print to the terminal (console backend). No SMTP setup needed locally.

---

## Project Structure

```
skillswap/
├── config/                  # Django project settings and root URLs
│   ├── settings.py
│   └── urls.py
├── core/                    # Main application
│   ├── migrations/
│   ├── static/core/
│   │   ├── style.css        # Full dark-theme design system
│   │   └── hero.jpg
│   ├── templates/core/      # All HTML templates
│   ├── templatetags/
│   │   └── avatar_tags.py   # Reusable {% avatar %} template tag
│   ├── context_processors.py
│   ├── models.py            # Profile, Message, Notification, ExchangeRequest
│   ├── views.py
│   ├── urls.py
│   ├── forms.py             # SignUpForm with email uniqueness validation
│   └── tests.py             # 14 skill validation tests
├── media/                   # Uploaded profile pictures (git-ignored)
├── staticfiles/             # Collected static files for production
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
```

---

## Running Tests

```bash
python manage.py test core.tests
```

---

## Production Deployment Checklist

- [ ] Set `DEBUG=False` in `.env`
- [ ] Set a strong `DJANGO_SECRET_KEY`
- [ ] Set `ALLOWED_HOSTS` to your domain
- [ ] Set `DATABASE_URL` to a PostgreSQL connection string
- [ ] Set `CSRF_TRUSTED_ORIGINS` to your domain with protocol e.g. `https://skillswap.example.com`
- [ ] Set email env vars for password reset to work
- [ ] Run `python manage.py collectstatic`
- [ ] Serve with Gunicorn: `gunicorn config.wsgi:application`

---

## Admin Panel

Access the Django admin at **/admin/** after creating a superuser. From there you can manage users, profiles, messages, notifications, and exchange requests.
