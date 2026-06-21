# MyProject — Django Basics

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.0-092E20?style=for-the-badge&logo=django&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

A modern Django 6.0 starter project with a beautiful, interactive frontend landing page.

---

## Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Usage](#-usage)
- [Contributing](#-contributing)
- [License](#-license)

---

## Features

- **Django 6.0** — Latest version of the Python web framework
- **Beautiful Landing Page** — A modern, responsive frontend with glassmorphism design
- **Interactive UI** — Smooth animations, hover effects, and dynamic particle background
- **Dark Mode** — Sleek dark-themed interface out of the box
- **Responsive Design** — Looks great on desktop, tablet, and mobile
- **Admin Panel** — Django's built-in admin interface at `/admin/`
- **SQLite Database** — Lightweight, zero-config database for development

---

## Tech Stack

| Layer     | Technology         |
|-----------|--------------------|
| Backend   | Django 6.0 (Python) |
| Frontend  | HTML5, CSS3, JavaScript (Vanilla) |
| Database  | SQLite3            |
| Server    | Django Development Server |

---

## Project Structure

```
myproject/
├── manage.py                  # Django management script
├── myproject/                 # Django project configuration
│   ├── __init__.py
│   ├── settings.py            # Project settings
│   ├── urls.py                # URL routing
│   ├── views.py               # Views (serves the landing page)
│   ├── wsgi.py                # WSGI entry point
│   ├── asgi.py                # ASGI entry point
│   ├── templates/             # HTML templates
│   │   ├── base.html          # Base layout template
│   │   ├── index.html         # Landing page (extends base)
│   │   └── partials/          # Reusable section partials
│   │       ├── _navbar.html
│   │       ├── _hero.html
│   │       ├── _features.html
│   │       ├── _tech_stack.html
│   │       ├── _getting_started.html
│   │       └── _footer.html
│   └── static/                # Static assets
│       ├── css/
│       │   └── style.css      # Styles
│       └── js/
│           └── main.js        # JavaScript logic
└── README.md                  # This file
```

---

## Getting Started

### Prerequisites

- **Python 3.10+** installed
- **pip** package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/OyanibTech-iii/django-basics.git
   cd myproject
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate        # macOS/Linux
   venv\Scripts\activate           # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install django
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Start the development server**
   ```bash
   python manage.py runserver
   ```

6. **Open your browser** and navigate to:
   ```
   http://127.0.0.1:8000/
   ```

---

## Usage

| URL              | Description                  |
|------------------|------------------------------|
| `/`              | Landing page                 |
| `/admin/`        | Django admin panel           |

### Creating a superuser

```bash
python manage.py createsuperuser
```

---

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## License

This project is open source and available under the [MIT License](LICENSE).

---

<p align="center">
  Built with love using Django 6.0
</p>
