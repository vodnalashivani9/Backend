from fastapi import FastAPI, HTTPException
import json
from models import User

app = FastAPI()

# Load users
def load_users():
    with open("users.json", "r") as f:
        return json.load(f)

# Save users
def save_users(data):
    with open("users.json", "w") as f:
        json.dump(data, f, indent=4)

# Home route
@app.get("/")
def home():
    return {"message": "User API running"}

# GET all users (search + sort)
@app.get("/users")
def get_users(search: str = None, sort: str = None, order: str = "asc"):
    users = load_users()

    if search:
        users = [u for u in users if search.lower() in u["name"].lower()]

    if sort:
        reverse = order == "desc"
        users = sorted(users, key=lambda x: x.get(sort, ""), reverse=reverse)

    return users

# GET single user
@app.get("/users/{user_id}")
def get_user(user_id: int):
    users = load_users()

    for user in users:
        if user["id"] == user_id:
            return user

    raise HTTPException(status_code=404, detail="User not found")

# CREATE user
@app.post("/users")
def create_user(user: User):
    users = load_users()

    new_user = user.dict()
    new_user["id"] = len(users) + 1

    users.append(new_user)
    save_users(users)

    return {"message": "User created", "user": new_user}

# UPDATE user
@app.put("/users/{user_id}")
def update_user(user_id: int, updated_user: User):
    users = load_users()

    for i, user in enumerate(users):
        if user["id"] == user_id:
            users[i].update(updated_user.dict())
            save_users(users)
            return {"message": "User updated"}

    raise HTTPException(status_code=404, detail="User not found")

# DELETE user
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    users = load_users()

    new_users = [u for u in users if u["id"] != user_id]

    if len(new_users) == len(users):
        raise HTTPException(status_code=404, detail="User not found")

    save_users(new_users)
    return {"message": "User deleted"}