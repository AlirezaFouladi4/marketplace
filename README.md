# Marketplace Backend

A RESTful backend API for an online marketplace, built with **Python**, **FastAPI**, and **PostgreSQL**.

The platform allows users to register, authenticate, create and manage their own vendors (stalls), and manage products.

## Features

### User Management

- User registration
- User login with JWT authentication
- Get current user information
- Update user profile
- Change password
- Delete user account

### Vendor Management

- Create a vendor
- Get all vendors
- Get vendor by ID
- Update vendor information
- Delete a vendor
- Ownership validation

### Product Management

- Create products for a vendor
- Get all products
- Get product by ID
- Get products by vendor
- Update product information
- Delete products
- Ownership validation

## Technologies

- Python
- FastAPI
- PostgreSQL
- Psycopg 3
- Pydantic
- JWT Authentication
- Argon2 Password Hashing
- uv

## Project Structure

```text
marketplace/
├── src/
│   └── marketplace/
│       ├── api/
│       │   ├── dependencies.py
│       │   └── endpoints/
│       │       └── v1/
│       │           ├── users.py
│       │           ├── vendors.py
│       │           └── products.py
│       ├── connections/
│       │   └── database.py
│       ├── data/
│       │   └── migrations/
│       │       └── 001_initial_schema.sql
│       ├── repositories/
│       │   ├── users.py
│       │   ├── vendors.py
│       │   └── products.py
│       ├── schemas/
│       │   ├── users.py
│       │   ├── vendors.py
│       │   └── products.py
│       ├── services/
│       │   ├── users.py
│       │   ├── vendors.py
│       │   └── products.py
│       ├── utils/
│       ├── app.py
│       └── config.py
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/AlirezaFouladi4/marketplace.git
cd marketplace
```

### 2. Install Dependencies

Make sure Python and uv are installed.

```bash
uv sync
```

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=marketplace
DB_USER=postgres
DB_PASSWORD=your_password

JWT_SECRET_KEY=your_secret_key
```

Replace the example values with your own PostgreSQL credentials and a secure JWT secret.

### 4. Set Up the Database

Create a PostgreSQL database named `marketplace`.

Then execute the SQL migration file:

```text
src/marketplace/data/migrations/001_initial_schema.sql
```

This migration creates the required database tables.

### 5. Run the Application

```bash
uv run fastapi dev src/marketplace/app.py
```

The API will be available at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI automatically generates interactive API documentation.

After starting the application, visit:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints

All API routes use the `/v1` prefix.

### Authentication and Users

| Method | Endpoint                | Description         |
| ------ | ----------------------- | ------------------- |
| POST   | `/v1/users`             | Register a user     |
| POST   | `/v1/auth/login`        | Login               |
| GET    | `/v1/users/me`          | Get current user    |
| PATCH  | `/v1/users/me`          | Update user profile |
| PATCH  | `/v1/users/me/password` | Change password     |
| DELETE | `/v1/users/me`          | Delete current user |

### Vendors

| Method | Endpoint                  | Description      |
| ------ | ------------------------- | ---------------- |
| POST   | `/v1/vendors`             | Create a vendor  |
| GET    | `/v1/vendors`             | Get all vendors  |
| GET    | `/v1/vendors/{vendor_id}` | Get vendor by ID |
| PATCH  | `/v1/vendors/{vendor_id}` | Update a vendor  |
| DELETE | `/v1/vendors/{vendor_id}` | Delete a vendor  |

### Products

| Method | Endpoint                           | Description         |
| ------ | ---------------------------------- | ------------------- |
| POST   | `/v1/vendors/{vendor_id}/products` | Create a product    |
| GET    | `/v1/products`                     | Get all products    |
| GET    | `/v1/products/{product_id}`        | Get product by ID   |
| GET    | `/v1/vendors/{vendor_id}/products` | Get vendor products |
| PATCH  | `/v1/products/{product_id}`        | Update a product    |
| DELETE | `/v1/products/{product_id}`        | Delete a product    |

## Authentication

The API uses JWT (JSON Web Token) for authentication.

Protected endpoints require a valid Bearer token in the Authorization header.

Users can obtain an access token by logging in through the authentication endpoint.

## License

This project was developed as a backend development project.
