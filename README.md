# Django Blog Project

A simple Django blog application for beginners to understand CRUD operations using Django and the default SQLite database.

---

## Features

- Create blog posts
- List all blog posts
- View a single blog post
- Simple UI using HTML and CSS
- SQLite database

---

## Tech Stack

- Python
- Django
- SQLite3
- HTML
- CSS

---

## Project Structure

```text
myproject/
|
├── blog/
│   ├── migrations/
│   ├── templates/
│   │   └── blog/
│   │       ├── list.html
│   │       ├── create.html
│   │       └── detail.html
│   ├── admin.py
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── myproject/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── db.sqlite3
└── manage.py
```

---

## Installation Steps

### 1. Install Python

Check your Python version:

```bash
python --version
```

### 2. Install Django

```bash
pip install django
```

### 3. Create Project

```bash
python -m django startproject myproject
cd myproject
```

### 4. Create App

```bash
python manage.py startapp blog
```

### 5. Add App in Settings

Open `settings.py` and add:

```python
INSTALLED_APPS = [
    'blog',
]
```

### 6. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

### 8. Run Server

```bash
python manage.py runserver
```

Open the browser at:

```text
http://127.0.0.1:8000/
```

---

## URLs

- Home (All Blogs): `/`
- Create Blog: `/create/`
- Blog Detail: `/blog/<id>/`

---

## Working Flow

User -> URL -> View -> Model -> Database -> Template -> Response

---

## Learning Outcomes

- Django MVT architecture
- CRUD operations
- Routing with URLs
- Django templates
- SQLite database usage

---

## Future Improvements

- Edit blog
- Delete blog
- Bootstrap UI
- Login system
- REST API

---

## Author

Beginner Django Project for learning web development.
