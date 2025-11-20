# RestaurantHub Development Guide

## Development Setup

### Prerequisites
- Python 3.13+
- pip
- Virtual environment (recommended)

### Initial Setup

1. **Clone or navigate to project directory**

2. **Create and activate virtual environment:**
```bash
python -m venv RestaurantHub_venv
# Windows:
RestaurantHub_venv\Scripts\activate
# Linux/Mac:
source RestaurantHub_venv/bin/activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Run migrations:**
```bash
python manage.py migrate
```

5. **Create superuser:**
```bash
python manage.py createsuperuser
```

6. **Run development server:**
```bash
python manage.py runserver
```

7. **Access the application:**
- Home: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

## Project Structure

```
RestaurantHub/
├── accounts/              # User management
│   ├── models.py         # User model
│   ├── views.py          # Auth views
│   ├── forms.py          # Registration/login forms
│   └── urls.py           # Account URLs
│
├── restaurants/          # Restaurant features
│   ├── models.py         # Restaurant, Dish, Category models
│   ├── views.py          # Restaurant browsing views
│   └── urls.py           # Restaurant URLs
│
├── orders/               # Order management
│   ├── models.py         # Order, OrderItem models
│   ├── views.py          # Cart and checkout views
│   └── urls.py           # Order URLs
│
├── admin_panel/          # Admin features
│   ├── views.py          # Admin dashboard views
│   └── urls.py           # Admin URLs
│
├── RestaurantHub/        # Project config
│   ├── settings.py       # Django settings
│   ├── urls.py           # Root URLs
│   └── wsgi.py           # WSGI config
│
├── templates/            # Base templates
├── static/               # Static files
├── media/                # User uploads
└── docs/                 # Documentation
```

## Code Style Guidelines

### Python Code
- Follow PEP 8 style guide
- Use meaningful variable names
- Add comments for complex logic
- Keep functions focused and small
- Use docstrings for functions/classes

### Django Best Practices
- Use `get_object_or_404()` for object retrieval
- Use `@login_required` for protected views
- Use forms for user input
- Use model methods for business logic
- Keep views thin, models fat

### Template Guidelines
- Use template inheritance
- Keep templates DRY (Don't Repeat Yourself)
- Use template tags for reusable logic
- Separate concerns (HTML, CSS, JS)

## Adding New Features

### Adding a New Model

1. **Define model in `models.py`:**
```python
class NewModel(models.Model):
    name = models.CharField(max_length=100)
    # ... other fields
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name
```

2. **Create migration:**
```bash
python manage.py makemigrations
python manage.py migrate
```

3. **Register in admin:**
```python
# admin.py
from django.contrib import admin
from .models import NewModel

@admin.register(NewModel)
class NewModelAdmin(admin.ModelAdmin):
    list_display = ['name']
```

### Adding a New View

1. **Create view function:**
```python
# views.py
def new_view(request):
    # view logic
    context = {}
    return render(request, 'app/template.html', context)
```

2. **Add URL pattern:**
```python
# urls.py
from . import views

urlpatterns = [
    path('new-url/', views.new_view, name='new_view'),
]
```

3. **Create template:**
```html
<!-- templates/app/template.html -->
{% extends 'base.html' %}
{% block content %}
<!-- template content -->
{% endblock %}
```

### Adding a New App

1. **Create app:**
```bash
python manage.py startapp app_name
```

2. **Add to INSTALLED_APPS:**
```python
# settings.py
INSTALLED_APPS = [
    # ...
    'app_name',
]
```

3. **Create models, views, URLs as needed**

## Database Management

### Creating Migrations
```bash
python manage.py makemigrations
```

### Applying Migrations
```bash
python manage.py migrate
```

### Rolling Back Migrations
```bash
python manage.py migrate app_name migration_number
```

### Database Shell
```bash
python manage.py shell
```

## Testing

### Running Tests
```bash
python manage.py test
```

### Writing Tests
```python
# tests.py
from django.test import TestCase
from .models import ModelName

class ModelNameTestCase(TestCase):
    def setUp(self):
        # setup test data
        pass
    
    def test_something(self):
        # test logic
        self.assertEqual(1, 1)
```

## Debugging

### Django Debug Toolbar
1. Install: `pip install django-debug-toolbar`
2. Add to INSTALLED_APPS
3. Add to MIDDLEWARE
4. Configure URLs

### Logging
```python
import logging
logger = logging.getLogger(__name__)

def view_function(request):
    logger.debug('Debug message')
    logger.info('Info message')
    logger.warning('Warning message')
    logger.error('Error message')
```

## Common Tasks

### Creating Sample Data
Use Django shell or management commands:
```python
python manage.py shell
>>> from restaurants.models import Category
>>> Category.objects.create(name="Appetizers")
```

### Managing Static Files
```bash
python manage.py collectstatic
```

### Creating Management Commands
```python
# management/commands/command_name.py
from django.core.management.base import BaseCommand

class Command(BaseCommand):
    help = 'Command description'
    
    def handle(self, *args, **options):
        # command logic
        pass
```

## Version Control

### Git Workflow
1. Create feature branch: `git checkout -b feature-name`
2. Make changes
3. Commit: `git commit -m "Description"`
4. Push: `git push origin feature-name`
5. Create pull request

### .gitignore
Ensure these are ignored:
- `__pycache__/`
- `*.pyc`
- `db.sqlite3`
- `venv/`
- `media/`
- `.env`

## Performance Optimization

### Database Queries
- Use `select_related()` for ForeignKey
- Use `prefetch_related()` for ManyToMany
- Use `only()` or `defer()` to limit fields
- Add database indexes

### Caching
```python
from django.core.cache import cache

# Cache data
cache.set('key', 'value', 3600)

# Retrieve cached data
value = cache.get('key')
```

## Security Considerations

1. **Never commit SECRET_KEY**
2. **Use environment variables for secrets**
3. **Validate all user input**
4. **Use CSRF protection**
5. **Sanitize user-generated content**
6. **Use parameterized queries**
7. **Implement rate limiting**
8. **Keep dependencies updated**

## Troubleshooting

### Common Issues

**Migration conflicts:**
- Delete migration files (except __init__.py)
- Recreate migrations
- Apply migrations

**Import errors:**
- Check PYTHONPATH
- Verify virtual environment is activated
- Check INSTALLED_APPS

**Template not found:**
- Check TEMPLATES setting
- Verify template path
- Check APP_DIRS setting

**Static files not loading:**
- Run collectstatic
- Check STATIC_URL and STATIC_ROOT
- Verify static file configuration

## Resources

- Django Documentation: https://docs.djangoproject.com/
- Django Tutorial: https://docs.djangoproject.com/en/stable/intro/tutorial01/
- Python Style Guide: https://www.python.org/dev/peps/pep-0008/
- Django Best Practices: https://docs.djangoproject.com/en/stable/misc/design-philosophies/

## Getting Help

1. Check Django documentation
2. Review project documentation in `/docs/`
3. Check Django forums
4. Review error messages carefully
5. Use Django debug toolbar
6. Check server logs

