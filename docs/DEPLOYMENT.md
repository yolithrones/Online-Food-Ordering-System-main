# RestaurantHub Deployment Guide

## Pre-Deployment Checklist

### 1. Security Settings

Update `RestaurantHub/settings.py`:

```python
# Change these for production
DEBUG = False
SECRET_KEY = 'your-secret-key-here'  # Generate a new one!
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
```

**Generate a new SECRET_KEY:**
```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

### 2. Database Configuration

For production, switch from SQLite to PostgreSQL or MySQL:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'restauranthub_db',
        'USER': 'db_user',
        'PASSWORD': 'db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### 3. Static Files

Configure static file serving:

```python
STATIC_ROOT = BASE_DIR / 'staticfiles'
```

Run collectstatic:
```bash
python manage.py collectstatic --noinput
```

### 4. Media Files

For production, use cloud storage (AWS S3, Google Cloud Storage, etc.):

```python
# Install: pip install django-storages boto3
DEFAULT_FILE_STORAGE = 'storages.backends.s3boto3.S3Boto3Storage'
AWS_STORAGE_BUCKET_NAME = 'your-bucket-name'
AWS_S3_REGION_NAME = 'us-east-1'
```

Or configure nginx to serve media files.

### 5. Environment Variables

Use environment variables for sensitive data:

```python
import os
from pathlib import Path

SECRET_KEY = os.environ.get('SECRET_KEY')
DEBUG = os.environ.get('DEBUG', 'False') == 'True'
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ.get('DB_NAME'),
        'USER': os.environ.get('DB_USER'),
        'PASSWORD': os.environ.get('DB_PASSWORD'),
        'HOST': os.environ.get('DB_HOST', 'localhost'),
    }
}
```

## Deployment Options

### Option 1: Deploy to Heroku

1. **Install Heroku CLI and login**

2. **Create Procfile:**
```
web: gunicorn RestaurantHub.wsgi --log-file -
```

3. **Create runtime.txt:**
```
python-3.13.1
```

4. **Install gunicorn:**
```bash
pip install gunicorn
pip freeze > requirements.txt
```

5. **Initialize git and deploy:**
```bash
git init
git add .
git commit -m "Initial commit"
heroku create your-app-name
git push heroku main
heroku run python manage.py migrate
heroku run python manage.py createsuperuser
```

### Option 2: Deploy to DigitalOcean App Platform

1. Connect your GitHub repository
2. Configure build settings:
   - Build command: `pip install -r requirements.txt && python manage.py collectstatic --noinput`
   - Run command: `gunicorn RestaurantHub.wsgi`
3. Set environment variables
4. Deploy

### Option 3: Deploy to AWS (EC2 + RDS)

1. **Launch EC2 instance** (Ubuntu recommended)

2. **Install dependencies:**
```bash
sudo apt update
sudo apt install python3-pip python3-venv nginx postgresql
```

3. **Clone and setup project:**
```bash
git clone your-repo-url
cd RestaurantHub
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn
```

4. **Configure PostgreSQL:**
```bash
sudo -u postgres psql
CREATE DATABASE restauranthub_db;
CREATE USER db_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE restauranthub_db TO db_user;
\q
```

5. **Run migrations:**
```bash
python manage.py migrate
python manage.py collectstatic
```

6. **Configure Gunicorn:**
Create `/etc/systemd/system/gunicorn.service`:
```ini
[Unit]
Description=gunicorn daemon
After=network.target

[Service]
User=ubuntu
Group=www-data
WorkingDirectory=/home/ubuntu/RestaurantHub
ExecStart=/home/ubuntu/RestaurantHub/venv/bin/gunicorn \
    --access-logfile - \
    --workers 3 \
    --bind unix:/home/ubuntu/RestaurantHub/gunicorn.sock \
    RestaurantHub.wsgi:application

[Install]
WantedBy=multi-user.target
```

7. **Configure Nginx:**
Create `/etc/nginx/sites-available/restauranthub`:
```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location /static/ {
        alias /home/ubuntu/RestaurantHub/staticfiles/;
    }

    location /media/ {
        alias /home/ubuntu/RestaurantHub/media/;
    }

    location / {
        proxy_pass http://unix:/home/ubuntu/RestaurantHub/gunicorn.sock;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

8. **Enable and start services:**
```bash
sudo systemctl start gunicorn
sudo systemctl enable gunicorn
sudo ln -s /etc/nginx/sites-available/restauranthub /etc/nginx/sites-enabled
sudo nginx -t
sudo systemctl restart nginx
```

### Option 4: Deploy with Docker

1. **Create Dockerfile:**
```dockerfile
FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN python manage.py collectstatic --noinput

CMD ["gunicorn", "RestaurantHub.wsgi", "--bind", "0.0.0.0:8000"]
```

2. **Create docker-compose.yml:**
```yaml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DEBUG=False
      - SECRET_KEY=${SECRET_KEY}
    volumes:
      - ./media:/app/media
    depends_on:
      - db

  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=restauranthub_db
      - POSTGRES_USER=db_user
      - POSTGRES_PASSWORD=db_password
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

3. **Deploy:**
```bash
docker-compose up -d
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py createsuperuser
```

## Post-Deployment Tasks

1. **Create superuser:**
```bash
python manage.py createsuperuser
```

2. **Set up initial data:**
- Login as admin
- Create categories
- Create food types
- Add sample restaurants (optional)

3. **Configure email backend** (for password resets, notifications):
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
```

4. **Set up SSL/HTTPS:**
- Use Let's Encrypt for free SSL certificates
- Configure nginx to redirect HTTP to HTTPS

5. **Configure logging:**
```python
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'INFO',
            'class': 'logging.FileHandler',
            'filename': BASE_DIR / 'logs' / 'django.log',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'INFO',
            'propagate': True,
        },
    },
}
```

6. **Set up backups:**
- Database backups (daily)
- Media files backup
- Automated backup scripts

7. **Monitor performance:**
- Set up error tracking (Sentry)
- Monitor server resources
- Set up uptime monitoring

## Security Best Practices

1. **Keep dependencies updated:**
```bash
pip list --outdated
pip install --upgrade package-name
```

2. **Use environment variables** for secrets
3. **Enable HTTPS** only
4. **Set secure cookie flags:**
```python
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
```

5. **Configure CORS** if using API:
```python
CORS_ALLOWED_ORIGINS = [
    "https://yourdomain.com",
]
```

6. **Rate limiting** for API endpoints
7. **Regular security audits**

## Maintenance

### Regular Tasks

1. **Database backups** (daily)
2. **Update dependencies** (monthly)
3. **Review logs** (weekly)
4. **Monitor disk space**
5. **Update Django** when new versions are released

### Troubleshooting

**Common Issues:**

1. **Static files not loading:**
   - Run `collectstatic`
   - Check STATIC_ROOT and STATIC_URL settings
   - Verify nginx/webserver configuration

2. **Database connection errors:**
   - Check database credentials
   - Verify database server is running
   - Check firewall rules

3. **Media files not uploading:**
   - Check MEDIA_ROOT permissions
   - Verify storage backend configuration
   - Check disk space

4. **500 errors:**
   - Check Django logs
   - Verify DEBUG=False doesn't hide errors
   - Check server error logs

## Support

For issues or questions:
- Check Django documentation: https://docs.djangoproject.com/
- Review project README.md
- Check server logs
- Review error messages carefully

