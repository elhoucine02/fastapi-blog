# FastAPI Blog API 🚀

A production-ready RESTful Blog API built with **FastAPI**, **SQLAlchemy**, and **JWT Authentication**. Features clean architecture, comprehensive testing, and is designed for scalability.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

---

## ✨ Features

- 🔐 **JWT Authentication** - Secure token-based authentication
- 📝 **Blog CRUD** - Create, Read, Update, Delete blog posts
- 👤 **User Management** - User registration and profiles
- 🔒 **Authorization** - Users can only edit/delete their own posts
- 📄 **Pagination** - Efficient data loading with skip/limit
- 🛡️ **Password Hashing** - Secure password storage with Argon2
- 🗄️ **Database Flexibility** - PostgreSQL for production, SQLite for development
- 🧪 **Test Suite** - Pytest-based testing infrastructure

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| **FastAPI** | High-performance web framework |
| **SQLAlchemy 2.0** | ORM & database toolkit |
| **PostgreSQL** | Production database |
| **SQLite** | Development/testing database |
| **python-jose** | JWT token handling |
| **Pydantic** | Data validation |
| **pytest** | Testing framework |

---

## 📁 Project Structure

```
fastapi-blog/
├── blog/
│   ├── main.py              # Application entry point
│   ├── database.py          # Database configuration
│   ├── models.py            # SQLAlchemy models
│   ├── schemas.py           # Pydantic schemas
│   ├── messages.py          # Centralized messages
│   ├── hashing.py           # Password hashing
│   ├── JWTtoken.py          # JWT utilities
│   ├── routers/
│   │   ├── auth.py          # Authentication endpoints
│   │   ├── blog.py          # Blog endpoints
│   │   ├── user.py          # User endpoints
│   │   └── oauth2.py        # OAuth2 configuration
│   └── crud/
│       ├── blog.py          # Blog CRUD operations
│       └── user.py          # User CRUD operations
├── tests/
│   ├── conftest.py          # Pytest fixtures
│   ├── test_blog.py         # Blog tests
│   └── test_user.py         # User tests
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- PostgreSQL (optional, SQLite works for development)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/fastapi-blog.git
   cd fastapi-blog
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # or
   venv\Scripts\activate     # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

5. **Run the application**
   ```bash
   cd blog
   uvicorn main:app --reload
   ```

6. **Access the API**
   - API: http://localhost:8000
   - Docs: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

---

## ⚙️ Configuration

Create a `.env` file in the project root:

```env
# Database (optional - defaults to SQLite)
DATABASE_URL=postgresql://user:password@localhost:5432/blogdb

# JWT Secret (IMPORTANT: Change in production!)
SECRET_KEY=your-super-secret-key-change-this-in-production
```

### Database Options

| Option | Configuration |
|--------|---------------|
| **SQLite** (default) | No configuration needed |
| **PostgreSQL** | Set `DATABASE_URL` in `.env` |

---

## 📚 API Endpoints

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/auth/login` | User login, returns JWT token |

### Users

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/user/` | Register new user |
| `GET` | `/user/{id}` | Get user by ID |

### Blogs

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| `GET` | `/blog/` | List all blogs | ✅ |
| `GET` | `/blog/{id}` | Get blog by ID | ❌ |
| `POST` | `/blog/` | Create new blog | ✅ |
| `PUT` | `/blog/{id}` | Update blog | ✅ |
| `DELETE` | `/blog/{id}` | Delete blog | ✅ |

---

## 🧪 Running Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_blog.py

# Run with coverage
pytest --cov=blog
```

---

## 🔜 Roadmap

Upcoming features planned for future releases:

- [ ] **Admin Panel** - Administrative controls
- [ ] **Categories** - Organize blogs by category
- [ ] **Tags** - Multiple tags per blog
- [ ] **Comments** - User comments on blogs
- [ ] **Image Upload** - Media attachments
- [ ] **Search** - Full-text blog search
- [ ] **Rate Limiting** - API protection
- [ ] **Email Verification** - User email validation

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'feat: add amazing feature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 Commit Convention

This project follows [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: add new feature
fix: bug fix
docs: documentation changes
refactor: code refactoring
test: adding tests
chore: maintenance tasks
```

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👤 Author

**Your Name**

- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your LinkedIn](https://linkedin.com/in/yourprofile)

---

<p align="center">Made with ❤️ using FastAPI</p>
