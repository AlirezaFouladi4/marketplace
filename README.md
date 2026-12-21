# Marketplace Backend

A RESTful backend API for an online marketplace, built with **Python**, **FastAPI**, and **PostgreSQL**.

The platform allows users to register and authenticate, create and manage vendors, publish products, manage shopping carts, place orders, and use a wallet system.

## Features

### User Management & Authentication

- User registration and login
- JWT-based authentication
- Get current user information
- Update user profile
- Change password
- Delete user account
- Password hashing using Argon2
- Rate limiting on login requests

### Vendor Management

- Create a vendor
- Get all vendors
- Get vendor by ID
- Filter vendors by city
- Update vendor information
- Delete a vendor
- Ownership validation
- Pagination support

### Product Management

- Create products for a vendor
- Get all products
- Get product by ID
- Get products by vendor
- Update and delete products
- Ownership validation
- Product search by name and description
- Filter products by:
  - Minimum and maximum price
  - Minimum and maximum rating
  - Vendor city
- Sort products by:
  - Newest
  - Price
  - Number of sales
- Ascending and descending sort order
- Product rating and sales count
- Pagination support

### Shopping Cart

- Automatically create a cart for users
- Add products to the cart
- Update product quantities
- Remove products from the cart
- View cart items
- Product stock validation

### Orders

- Place orders using cart items
- Validate product stock and wallet balance
- Automatically update product stock
- Update product sales counts
- Clear the cart after successful order placement
- View order details
- Get user orders
- Search orders by product name

### Wallet & Payments

- Automatically create a wallet for users
- View wallet balance
- Deposit money into the wallet
- View wallet transaction history
- Pay for orders using wallet balance
- Record wallet transactions

The payment structure also includes payment method fields for future integration with external gateways and hybrid payments. Currently, wallet payment is implemented.

### Performance & Database Optimization

- PostgreSQL connection pooling
- Database indexing for frequently used queries
- Optimized product filtering and sorting
- Optimized sales count retrieval
- Optimized order queries
- Pagination to reduce unnecessary data retrieval
- Locust load testing
- Query performance analysis using PostgreSQL EXPLAIN ANALYZE

## Technologies

- Python 3.12+
- FastAPI
- PostgreSQL
- Psycopg 3
- Psycopg Pool
- Pydantic
- JWT Authentication
- Argon2 Password Hashing
- SlowAPI (Rate Limiting)
- Locust (Load Testing)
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
│       │           ├── products.py
│       │           ├── cart.py
│       │           ├── orders.py
│       │           └── wallet.py
│       ├── connections/
│       │   └── database.py
│       ├── data/
│       │   └── migrations/
│       ├── repositories/
│       │   ├── users.py
│       │   ├── vendors.py
│       │   ├── products.py
│       │   ├── cart.py
│       │   ├── orders.py
│       │   └── wallet.py
│       ├── schemas/
│       ├── services/
│       ├── utils/
│       │   └── rate_limit.py
│       ├── app.py
│       └── config.py
├── locustfile.py
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

The project follows a layered architecture:

- **API:** Handles HTTP requests and responses.
- **Services:** Contains business logic.
- **Repositories:** Handles database operations.
- **Schemas:** Defines request and response models.
- **Connections:** Manages database connections.
- **Data:** Contains database migrations.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/AlirezaFouladi4/marketplace.git
cd marketplace
```

### 2. Install Dependencies

Make sure Python 3.12+ and uv are installed.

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

JWT_SECRET_KEY=your_secure_secret_key
```

Replace the example values with your own PostgreSQL credentials and a secure JWT secret.

### 4. Set Up the Database

Create a PostgreSQL database named `marketplace`.

Execute the SQL migration files located in:

```text
src/marketplace/data/migrations/
```

Run the migrations in numerical order to create the database schema and apply subsequent changes.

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

| Method | Endpoint                | Description          |
| ------ | ----------------------- | -------------------- |
| POST   | `/v1/users`             | Register a user      |
| POST   | `/v1/auth/login`        | Login and obtain JWT |
| GET    | `/v1/users/me`          | Get current user     |
| PATCH  | `/v1/users/me`          | Update user profile  |
| PATCH  | `/v1/users/me/password` | Change password      |
| DELETE | `/v1/users/me`          | Delete current user  |

### Vendors

| Method | Endpoint                  | Description                              |
| ------ | ------------------------- | ---------------------------------------- |
| POST   | `/v1/vendors`             | Create a vendor                          |
| GET    | `/v1/vendors`             | Get vendors (city filter and pagination) |
| GET    | `/v1/vendors/{vendor_id}` | Get vendor by ID                         |
| PATCH  | `/v1/vendors/{vendor_id}` | Update vendor                            |
| DELETE | `/v1/vendors/{vendor_id}` | Delete vendor                            |

### Products

| Method | Endpoint                           | Description                                               |
| ------ | ---------------------------------- | --------------------------------------------------------- |
| POST   | `/v1/vendors/{vendor_id}/products` | Create a product                                          |
| GET    | `/v1/products`                     | Get products with search, filters, sorting and pagination |
| GET    | `/v1/products/{product_id}`        | Get product by ID                                         |
| GET    | `/v1/vendors/{vendor_id}/products` | Get products by vendor                                    |
| PATCH  | `/v1/products/{product_id}`        | Update product                                            |
| DELETE | `/v1/products/{product_id}`        | Delete product                                            |

Product listing supports the following query parameters:

| Parameter                   | Description                            |
| --------------------------- | -------------------------------------- |
| `search`                    | Search by product name and description |
| `min_price` / `max_price`   | Filter by price range                  |
| `min_rating` / `max_rating` | Filter by rating range                 |
| `city`                      | Filter by vendor city                  |
| `sort_by`                   | `newest`, `price`, or `sales`          |
| `sort_order`                | `asc` or `desc`                        |
| `limit`                     | Number of results (maximum 100)        |
| `offset`                    | Pagination offset                      |

### Shopping Cart

| Method | Endpoint                   | Description               |
| ------ | -------------------------- | ------------------------- |
| GET    | `/v1/cart`                 | View shopping cart        |
| POST   | `/v1/cart/items`           | Add product to cart       |
| PATCH  | `/v1/cart/items/{item_id}` | Update cart item quantity |
| DELETE | `/v1/cart/items/{item_id}` | Remove item from cart     |

### Orders

| Method | Endpoint                | Description                                    |
| ------ | ----------------------- | ---------------------------------------------- |
| POST   | `/v1/orders`            | Place an order                                 |
| GET    | `/v1/orders`            | Get user orders (optional product-name search) |
| GET    | `/v1/orders/{order_id}` | Get order details                              |

### Wallet

| Method | Endpoint                  | Description                    |
| ------ | ------------------------- | ------------------------------ |
| GET    | `/v1/wallet`              | Get wallet balance             |
| POST   | `/v1/wallet/deposit`      | Deposit money into wallet      |
| GET    | `/v1/wallet/transactions` | Get wallet transaction history |

## Authentication

The API uses JWT (JSON Web Token) for authentication.

Protected endpoints require a valid Bearer token in the Authorization header.

Users can obtain an access token by logging in through:

```text
POST /v1/auth/login
```

Include the token in subsequent requests:

```text
Authorization: Bearer YOUR_ACCESS_TOKEN
```

## Load Testing

The project uses Locust to simulate concurrent users and evaluate API performance.

Run Locust with:

```bash
uv run locust -f locustfile.py --host http://127.0.0.1:8000
```

Then open:

```text
http://localhost:8089
```

## License

This project was developed as a backend development project.
