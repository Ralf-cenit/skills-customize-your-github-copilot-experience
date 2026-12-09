# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a small REST API with FastAPI to practice defining routes, validating request data, returning JSON responses, and implementing CRUD operations.

## 📝 Tasks

### 🛠️ Create the FastAPI Application

#### Description
Set up a FastAPI application and define routes that return basic JSON responses.

#### Requirements
Completed program should:

- Create a FastAPI app instance.
- Define a `GET /` route that returns a welcome message.
- Define a `GET /health` route that confirms the API is running.
- Start the application with Uvicorn.

### 🛠️ Define an Item Model

#### Description
Create a Pydantic model for items and use it to validate data sent to the API.

#### Requirements
Completed program should:

- Define an `Item` model with `name`, `description`, and `price` fields.
- Require `name` and `price` values.
- Make `description` optional.
- Reject invalid request data with FastAPI's default validation response.
- Define a `POST /items` route that accepts an `Item` and returns it.

### 🛠️ Implement Item CRUD Operations

#### Description
Use an in-memory dictionary to create, read, update, and delete items.

#### Requirements
Completed program should:

- Store items using item IDs as dictionary keys.
- Add a `POST /items/{item_id}` route that creates an item.
- Add a `GET /items/{item_id}` route that retrieves an item or returns a 404 response.
- Add a `PUT /items/{item_id}` route that updates an existing item.
- Add a `DELETE /items/{item_id}` route that removes an item.
- Return appropriate success or not-found status codes for each operation.

