# 🚀 User Management REST API

## 📌 Project Overview

This project is a **User Management REST API** built using **FastAPI (Python)**. It allows users to perform basic CRUD (Create, Read, Update, Delete) operations along with search and sorting functionality.

---

## 🛠️ Tech Stack

* **Backend:** FastAPI (Python)
* **Server:** Uvicorn
* **Database:** JSON file (users.json)
* **Validation:** Pydantic

---

## 📂 Project Structure

```
user-api-project/
│
├── main.py        # Main application file
├── models.py      # Data validation model
├── users.json     # Data storage (acts as database)
```

---

## ⚙️ Installation & Setup

### 1. Clone or Download Project

```bash
git clone <your-repo-link>
cd user-api-project
```

### 2. Install Dependencies

```bash
pip install fastapi uvicorn
```

### 3. Run the Server

```bash
python -m uvicorn main:app --reload
```

### 4. Open in Browser

* API Base URL: http://127.0.0.1:8000/
* Swagger UI: http://127.0.0.1:8000/docs

---

## 📌 API Endpoints

### 🔍 Get All Users

```
GET /users
```

**Query Params:**

* `search` → Filter users by name
* `sort` → Sort field (e.g., name)
* `order` → asc / desc

---

### 🔎 Get User by ID

```
GET /users/{user_id}
```

---

### ➕ Create User

```
POST /users
```

**Request Body:**

```json
{
  "name": "Kiran",
  "email": "kiran@gmail.com",
  "age": 23
}
```

---

### ✏️ Update User

```
PUT /users/{user_id}
```

**Request Body:**

```json
{
  "name": "Updated Name",
  "email": "updated@gmail.com",
  "age": 24
}
```

---

### ❌ Delete User

```
DELETE /users/{user_id}
```

---

## 📊 Features

* ✅ CRUD Operations (Create, Read, Update, Delete)
* 🔍 Search functionality
* ↕️ Sorting (ascending & descending)
* 📁 JSON-based data storage
* ⚡ FastAPI automatic Swagger documentation
* ❗ Error handling using HTTPException

---

## 🧪 Testing

You can test all APIs using:

* Swagger UI → http://127.0.0.1:8000/docs

---

## 🎥 Demo

Screen recording demonstrating:

* GET, POST, PUT, DELETE operations
* Search and sorting functionality

---

## 👩‍💻 Author

**Shivani**

---

## 📌 Notes

* This project uses a JSON file as a simple database.
* IDs are auto-incremented.
* Suitable for small-scale applications and learning purposes.

---

## 🚀 Future Improvements

* Add database (MongoDB / MySQL)
* Add authentication (JWT)
* Deploy API online (Render / Railway)
* Add frontend (React)

---
