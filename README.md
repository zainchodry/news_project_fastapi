# News API - FastAPI Project

A comprehensive news management system built with FastAPI, featuring user authentication, article management, comments, bookmarks, reactions, and notifications.

## Features

- **User Authentication**: Secure user registration and login with JWT tokens
- **Article Management**: Create, read, update, and delete articles
- **Categories**: Organize articles by categories
- **Comments**: Users can comment on articles
- **Reactions**: Like/react to articles and comments
- **Bookmarks**: Bookmark articles for later reading
- **Notifications**: Real-time notification system for user interactions
- **User Profiles**: User profile management and customization

## Tech Stack

- **Backend Framework**: FastAPI
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Authentication**: JWT (JSON Web Tokens) with bcrypt password hashing
- **Validation**: Pydantic
- **Server**: Uvicorn ASGI server
- **Environment Management**: Python-dotenv

## Project Structure

```
news_project_fastapi/
├── app/
│   ├── main.py                 # Application entry point
│   ├── config.py               # Configuration settings
│   ├── database.py             # Database connection
│   ├── models/                 # Database models
│   │   ├── article.py
│   │   ├── bookmark.py
│   │   ├── category.py
│   │   ├── comment.py
│   │   ├── notification.py
│   │   ├── profile.py
│   │   ├── reaction.py
│   │   └── user.py
│   ├── routes/                 # API endpoint routes
│   │   ├── articles.py
│   │   ├── auth.py
│   │   ├── bookmarks.py
│   │   ├── categories.py
│   │   ├── comments.py
│   │   ├── notifications.py
│   │   ├── profiles.py
│   │   └── reactions.py
│   ├── schemas/                # Pydantic schemas for validation
│   │   ├── article.py
│   │   ├── auth.py
│   │   ├── bookmark.py
│   │   ├── category.py
│   │   ├── comment.py
│   │   ├── notification.py
│   │   ├── profile.py
│   │   ├── reaction.py
│   │   └── user.py
│   └── utils/                  # Utility functions
│       └── dependencies.py
├── requirements.txt            # Project dependencies
├── .gitignore                  # Git ignore file
└── README.md                   # This file
```

## Installation

### Prerequisites

- Python 3.8 or higher
- PostgreSQL database
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository**:

   ```bash
   git clone <repository-url>
   cd news_project_fastapi
   ```

2. **Create a virtual environment**:

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**:
   Create a `.env` file in the project root:

   ```
   DATABASE_URL=postgresql://username:password@localhost:5432/news_db
   SECRET_KEY=your-secret-key-here
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

5. **Create database**:

   ```bash
   # Using PostgreSQL
   createdb news_db
   ```

6. **Run migrations** (if applicable):

   ```bash
   # Execute any database initialization scripts
   ```

7. **Start the server**:

   ```bash
   uvicorn app.main:app --reload
   ```

   The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, you can access:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## API Endpoints

### Authentication

- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login user
- `POST /api/auth/logout` - Logout user

### Articles

- `GET /api/articles` - Get all articles
- `POST /api/articles` - Create a new article
- `GET /api/articles/{id}` - Get article by ID
- `PUT /api/articles/{id}` - Update article
- `DELETE /api/articles/{id}` - Delete article

### Categories

- `GET /api/categories` - Get all categories
- `POST /api/categories` - Create category
- `GET /api/categories/{id}` - Get category by ID
- `PUT /api/categories/{id}` - Update category
- `DELETE /api/categories/{id}` - Delete category

### Comments

- `GET /api/comments` - Get all comments
- `POST /api/comments` - Create comment
- `GET /api/comments/{id}` - Get comment by ID
- `PUT /api/comments/{id}` - Update comment
- `DELETE /api/comments/{id}` - Delete comment

### Reactions

- `POST /api/reactions` - Create reaction
- `DELETE /api/reactions/{id}` - Delete reaction
- `GET /api/reactions/{target_id}` - Get reactions for target

### Bookmarks

- `GET /api/bookmarks` - Get user's bookmarks
- `POST /api/bookmarks` - Create bookmark
- `DELETE /api/bookmarks/{id}` - Remove bookmark

### Notifications

- `GET /api/notifications` - Get user notifications
- `PUT /api/notifications/{id}/read` - Mark as read
- `DELETE /api/notifications/{id}` - Delete notification

### Profiles

- `GET /api/profiles/{user_id}` - Get user profile
- `PUT /api/profiles/{user_id}` - Update user profile
- `GET /api/profiles/me` - Get current user profile

## Dependencies

Key dependencies include:

- **fastapi**: Web framework for building APIs
- **uvicorn**: ASGI web server
- **sqlalchemy**: SQL toolkit and Object Relational Mapper
- **psycopg2-binary**: PostgreSQL adapter for Python
- **pydantic**: Data validation and parsing
- **python-jose**: JWT token handling
- **passlib**: Password hashing
- **bcrypt**: Secure password hashing
- **python-dotenv**: Environment variable management
- **email-validator**: Email validation

See `requirements.txt` for the complete list and versions.

## Environment Variables

Create a `.env` file in the root directory with the following variables:

```
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/news_db

# JWT Settings
SECRET_KEY=your-very-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Server
DEBUG=True
```

## Development

### Running Tests

```bash
pytest
```

### Code Style

The project uses PEP 8 style guidelines. Consider using:

```bash
pip install flake8 black
black app/
flake8 app/
```

### Database Migrations

If using Alembic for migrations:

```bash
alembic init alembic
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
```

## Deployment

### Production Deployment

For production, use a proper ASGI server:

```bash
gunicorn app.main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker
```

### Docker Deployment

Create a `Dockerfile`:

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build and run:

```bash
docker build -t news-api .
docker run -p 8000:8000 --env-file .env news-api
```

## Security Considerations

- Always use HTTPS in production
- Keep your `SECRET_KEY` secure and use a strong, random value
- Use environment variables for sensitive data (never commit `.env`)
- Implement rate limiting for API endpoints
- Validate and sanitize all user inputs
- Use CORS appropriately
- Keep dependencies updated

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Troubleshooting

### Database Connection Issues

- Ensure PostgreSQL is running
- Verify `DATABASE_URL` in `.env`
- Check database credentials

### Port Already in Use

```bash
# Change port
uvicorn app.main:app --port 8001
```

### Import Errors

```bash
# Reinstall dependencies
pip install --upgrade --force-reinstall -r requirements.txt
```

## License

This project is licensed under the MIT License - see LICENSE file for details.

## Support

For issues, questions, or suggestions, please open an issue in the repository.

---

**Last Updated**: March 2026
