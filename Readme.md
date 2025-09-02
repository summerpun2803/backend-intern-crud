

---

# 🌿 LawVriksh Blog API

A FastAPI-based blog management system implementing full CRUD operations, authentication, likes, and comments.

---

## ✅ Features

- 🔐 JWT Authentication (login, protected routes)
- 📝 Create, Read, Update, Delete blog posts
- 💬 Add and view comments
- 👍 Like/unlike blog posts (one per user)
- 🛡️ Input validation with Pydantic
- 🧪 Built with FastAPI, SQLAlchemy, SQLite

---

## 🚀 Project Structure

```
backend-intern-crud/
├── src/
│   ├── main.py          # API routes
│   ├── models.py        # Database models
│   ├── schemas.py       # Pydantic schemas
│   ├── crud.py          # Database operations
│   ├── auth.py          # JWT authentication
│   └── database.py      # DB connection
├── blog.db              # SQLite database (auto-generated)
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup & Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/backend-intern-crud.git
   cd backend-intern-crud
   ```

2. **Create a virtual environment**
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

4. **Run the server**
   ```bash
   uvicorn src.main:app --reload
   ```

👉 Server will start at `http://127.0.0.1:8000`

---

## 🔐 Authentication Flow

1. **Register a user**
   ```http
   POST /users
   Content-Type: application/json

   {
     "username": "alice",
     "password": "secret123"
   }
   ```

2. **Get JWT token**
   - Use **`x-www-form-urlencoded`** body
   ```http
   POST /api/token
   username=alice
   password=secret123
   ```
   Returns:
   ```json
   {
     "access_token": "eyJ...",
     "token_type": "bearer"
   }
   ```

3. **Use token in headers**
   ```
   Authorization: Bearer eyJ...
   ```

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|-------|---------|-------------|
| `POST` | `/users` | Register new user |
| `POST` | `/api/token` | Get JWT token |
| `GET` | `/api/posts` | List all blog posts |
| `GET` | `/api/posts/{id}` | Get single post |
| `POST` | `/api/posts` | Create new post (auth) |
| `PUT` | `/api/posts/{id}` | Update post (own post only) |
| `DELETE` | `/api/posts/{id}` | Delete post (own post only) |
| `POST` | `/api/posts/{id}/comment` | Add comment (auth) |
| `GET` | `/api/posts/{id}/comments` | View comments |
| `POST` | `/api/posts/{id}/like` | Like a post (once only) |

---

## 🧪 Testing with Postman

A Postman collection is included:
- ✅ Covers all CRUD operations
- ✅ Shows authorized vs. unauthorized requests
- ✅ Includes sample success/error responses
- ✅ Demonstrates like & comment workflows

👉 Import `postman-collection.json` into Postman to test.

---

## 📦 Requirements

```txt
fastapi
uvicorn
python-jose[cryptography]
passlib[bcrypt]
pydantic
sqlalchemy
```

---

## 📁 Database

- Uses **SQLite** (`blog.db`)
- Schema auto-generated on first run
- Delete `blog.db` to reset data

---

## 📄 Final Notes

- All write operations are protected with JWT.
- Passwords are securely hashed using `bcrypt`.
- Follows FastAPI best practices.
- Ready for deployment pipeline (see report).

---
