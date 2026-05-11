# Django Storefront

A full-featured e-commerce platform built with Django REST Framework, featuring product management, user authentication, shopping cart, orders, and real-time notifications.

## Features

- **User Authentication**: JWT-based authentication with Djoser
- **Product Management**: Full CRUD operations for products and collections
- **Shopping Cart**: Add, update, and remove items from cart
- **Order Management**: Place orders and track order history
- **Reviews & Ratings**: Product review system
- **Image Upload**: Product image management with Pillow
- **Caching**: Redis-based caching for improved performance
- **Async Tasks**: Celery for background task processing
- **Email Notifications**: Templated email system
- **API Documentation**: RESTful API with filtering and pagination
- **Admin Panel**: Django admin interface for management
- **Performance Monitoring**: Django Silk for profiling
- **CORS Support**: Cross-origin resource sharing enabled

## Tech Stack

- **Backend**: Django 6.0.4, Django REST Framework 3.17.1
- **Database**: MySQL 8.0
- **Cache/Broker**: Redis 7
- **Task Queue**: Celery 5.6.3
- **Authentication**: JWT (djangorestframework-simplejwt)
- **Image Processing**: Pillow 12.2.0
- **Email**: MailHog (development)

## Prerequisites

- Python 3.12+
- MySQL 8.0
- Redis
- Docker & Docker Compose (optional)

## Installation

### Local Setup

1. **Clone the repository**
```bash
git clone <repository-url>
cd storefront2
```

2. **Create virtual environment**
```bash
python -m venv myenv
myenv\Scripts\activate  # Windows
source myenv/bin/activate  # Linux/Mac
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**

Create a `.env` file in the project root:
```env
SECRET_KEY=your-secret-key-here
DEBUG=True

# Database
DB_ENGINE=django.db.backends.mysql
DB_NAME=storefront
DB_USER=root
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=3306

# Redis
CELERY_BROKER_URL=redis://127.0.0.1:6379/1

# Django Log Level
DJANGO_LOG_LEVEL=INFO
```

5. **Run migrations**
```bash
python manage.py migrate
```

6. **Create superuser**
```bash
python manage.py createsuperuser
```

7. **Collect static files**
```bash
python manage.py collectstatic
```

8. **Run development server**
```bash
python manage.py runserver
```

9. **Start Celery worker** (in separate terminal)
```bash
celery -A storefront worker -l info
```

10. **Start Celery beat** (in separate terminal)
```bash
celery -A storefront beat -l info
```

### Docker Setup

1. **Build and start containers**
```bash
docker-compose up --build -d
```

2. **Run migrations**
```bash
docker-compose exec web python manage.py migrate
```

3. **Create superuser**
```bash
docker-compose exec web python manage.py createsuperuser
```

4. **Access the application**
- Django: http://localhost:8000
- Admin Panel: http://localhost:8000/admin
- MailHog UI: http://localhost:8025

5. **View logs**
```bash
docker-compose logs -f
```

6. **Stop containers**
```bash
docker-compose down
```

## Project Structure

```
storefront2/
├── core/                   # Core app (users, authentication)
│   ├── models.py
│   ├── serializers.py
│   ├── templates/
│   └── static/
├── store/                  # Store app (products, orders, cart)
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── filters.py
├── tags/                   # Tags app
├── likes/                  # Likes app
├── playground/             # Testing playground
├── storefront/             # Project settings
│   ├── settings/
│   │   ├── common.py
│   │   ├── dev.py
│   │   └── prod.py
│   ├── urls.py
│   └── celery.py
├── media/                  # User uploaded files
├── static/                 # Static files
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── manage.py
```

## API Endpoints

### Authentication
- `POST /auth/users/` - Register new user
- `POST /auth/jwt/create/` - Login (get JWT token)
- `POST /auth/jwt/refresh/` - Refresh JWT token
- `GET /auth/users/me/` - Get current user

### Products
- `GET /store/products/` - List all products
- `GET /store/products/{id}/` - Get product details
- `POST /store/products/` - Create product (admin)
- `PUT /store/products/{id}/` - Update product (admin)
- `DELETE /store/products/{id}/` - Delete product (admin)

### Collections
- `GET /store/collections/` - List all collections
- `GET /store/collections/{id}/` - Get collection details

### Cart
- `GET /store/carts/{id}/` - Get cart
- `POST /store/carts/` - Create cart
- `POST /store/carts/{id}/items/` - Add item to cart
- `PATCH /store/carts/{id}/items/{item_id}/` - Update cart item
- `DELETE /store/carts/{id}/items/{item_id}/` - Remove cart item

### Orders
- `GET /store/orders/` - List user orders
- `POST /store/orders/` - Create order
- `GET /store/orders/{id}/` - Get order details

### Reviews
- `GET /store/products/{id}/reviews/` - List product reviews
- `POST /store/products/{id}/reviews/` - Create review

## Configuration

### Settings Files

- `common.py` - Shared settings
- `dev.py` - Development settings
- `prod.py` - Production settings

Set environment variable to use specific settings:
```bash
export DJANGO_SETTINGS_MODULE=storefront.settings.dev
```

### Middleware

- CORS headers for cross-origin requests
- Debug toolbar for development
- Silk for performance profiling
- WhiteNoise for static file serving

### Caching

Redis caching configured with 10-minute timeout:
```python
CACHES = {
    "default": {
        "BACKEND": "django_redis.cache.RedisCache",
        "LOCATION": "redis://127.0.0.1:6379/2",
        "TIMEOUT": 10 * 60,
    }
}
```

## Testing

Run tests with pytest:
```bash
pytest
```

Run with coverage:
```bash
pytest --cov
```

## Performance Monitoring

Access Silk profiling at:
```
http://localhost:8000/silk/
```

## Deployment

### Production Checklist

1. Set `DEBUG=False` in production settings
2. Configure `ALLOWED_HOSTS`
3. Use strong `SECRET_KEY`
4. Set up proper database (MySQL/PostgreSQL)
5. Configure static file serving
6. Set up SSL/HTTPS
7. Configure email backend
8. Set up monitoring and logging
9. Use gunicorn/waitress for WSGI server
10. Set up reverse proxy (Nginx/Apache)

### Using Waitress (Windows)

```bash
pip install waitress
waitress-serve --port=8000 storefront.wsgi:application
```

### Using Gunicorn (Linux)

```bash
pip install gunicorn
gunicorn storefront.wsgi:application --bind 0.0.0.0:8000
```

## Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## License

This project is licensed under the MIT License.

## Support

For issues and questions, please open an issue on GitHub.
