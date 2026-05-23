import json
import uuid

from fastapi import FastAPI, HTTPException

api = FastAPI()
with open("users.json", 'r+') as file:
    users = json.load(file)
with open("posts.json", 'r+') as file:
    posts = json.load(file)


# Function to append new data to JSON file
def write_json(new_data, filename='user.json'):
    with open(filename, 'r+') as file:
        # Load existing data into a dictionary
        file_data = json.load(file)

        # Append new data to the 'emp_details' list
        file_data["emp_details"].append(new_data)

        # Move the cursor to the beginning of the file
        file.seek(0)

        # Write the updated data back to the file
        json.dump(file_data, file, indent=4)


# New data to append


# Call the function to append data
# write_json(new_employee)

@api.get("/adduser/{username}")
def adduser(username: str):
    user_uuid = uuid.uuid4()
    data_to_append = {
        "username": username,
    }
    return f"Added user {username}, with UUID {user_uuid}"
@api.get("/")
def test():
    user_uuid = uuid.uuid4()
    return user_uuid


@api.get("/{user_id}/posts")
def read_root(user_id: str):
    return posts[str(user_id)]


@api.get("/{user_id}/user")
def read_item(user_id: str, q: str | None = None):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")
    return {"userid": user_id, "username": users[user_id]["username"]}
