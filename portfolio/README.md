# Viratadityasingh Chouhan — Django Portfolio

A dark, terminal-themed portfolio built with Django.

## Quick Start

### 1. Install Django
```bash
pip install -r requirements.txt
```

### 2. Run migrations (creates DB + seeds your data)
```bash
python manage.py migrate
```

### 3. Create an admin account (optional)
```bash
python manage.py createsuperuser
```

### 4. Start the dev server
```bash
python manage.py runserver
```

Visit **http://127.0.0.1:8000** in your browser.

### Admin panel
Visit **http://127.0.0.1:8000/admin** to add/edit projects, skills, certificates, and view contact messages.

---

## Project Structure
```
portfolio/
├── manage.py
├── requirements.txt
├── portfolio/           # Django project config
│   ├── settings.py
│   └── urls.py
├── core/                # Main app
│   ├── models.py        # Skill, Project, Certificate, Achievement, ContactMessage
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── migrations/
│       ├── 0001_initial.py
│       └── 0002_populate_data.py   ← auto-seeds your CV data
├── templates/
│   └── core/home.html
└── static/
    ├── css/style.css
    └── js/main.js
```

## Features
- **7 sections**: Hero, Skills, Projects, Training, Certificates, Achievements, Education, Contact
- **Working contact form** — messages saved to DB, viewable in admin
- **Dark terminal aesthetic** with animated skill bars and scroll reveals
- **Responsive** for mobile
- **Admin panel** to manage all content

## Customizing
- Edit skills/projects/certs via `/admin` or directly in `0002_populate_data.py`
- Change colors in `static/css/style.css` (CSS variables at top)
- Add your photo: place `profile.jpg` in `static/images/` and reference it in the hero section
