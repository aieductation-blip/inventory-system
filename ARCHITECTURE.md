# ARCHITECTURE.md

## Overview

This document details the architecture of the **inventory-system**, a web application built with **FastAPI**, **PostgreSQL**, and **Redis**. The system manages inventory items with RESTful APIs, session caching, and persistent storage, structured with layered architecture principles.

---

## High-Level Components

+-------------------+        +---------------------+        +------------------------+
|    FastAPI API    |  --->  |       Services      |  --->  |       Models           |
|  (routes.py)      |        | (business logic)    |        | (Pydantic schemas &)   |
| (controllers)     |        |                     |        |   ORM models           |
+-------------------+        +---------------------+        +------------------------+
       |        |                       |
       |        |                       |
       v        v                       v
+--------------------------------------------------------------+
| Redis Cache (cache inventory data, session storage)          |
| (redis-py via redis library)                                    |
+--------------------------------------------------------------+
                   |
                   v
+--------------------------------------------------------------+
| PostgreSQL Database (Postgres via asyncpg or SQLModel)       |
| Tables: inventory_items, inventory_logs                      |
+--------------------------------------------------------------+

---

## Tech Stack Decisions

### FastAPI

- **Reason for choice**: Built on standard Python async features, FastAPI provides native async support, enabling efficient concurrent handling of inventory requests (`GET /items/{id}`, `POST /items`, `PUT /items/{id}`, `DELETE /items/{id}`).
- **Why over Flask**: Flask lacks built-in async support, limiting scalability. FastAPI's automatic data validation with Pydantic reduces bugs and accelerates development.

### PostgreSQL

- **Reason for choice**: Relational data suits inventory with transaction support, referential integrity. Uses `asyncpg` via SQLModel ORM for asynchronous database interactions.
- **Schema considerations**:
  - `inventory_items (id SERIAL PRIMARY KEY, name VARCHAR, quantity INTEGER, description TEXT)`
  - `inventory_logs (id SERIAL PRIMARY KEY, item_id INTEGER REFERENCES inventory_items(id), change INTEGER, timestamp TIMESTAMPTZ)`

### Redis

- **Reason for choice**: In-memory caching of inventory item summaries reduces database load. Uses redis-py client.
- **Use cases**:
  - Cache item counts (`GET /items/count`)
  - Store user session tokens and carts

---

## Data Flow & API Endpoints

### Example: Create an inventory item

- **Request**:
  - Method: `POST /items`
  - Body: `{ "name": "Widget", "quantity": 100, "description": "Standard widget" }`

- **Flow**:
  1. FastAPI route parses request, validates with Pydantic `NewItem` schema.
  2. Calls `InventoryService.create_item()` passing validated data.
  3. Service executes SQL `INSERT` into `inventory_items`.
  4. On success, invalidates relevant Redis cache keys (`inventory_count`, specific item cache).
  5. Returns the created item with ID.

### Example: Retrieve inventory item

- **Request**:
  - Method: `GET /items/{id}`
  - URL: `/items/42`

- **Flow**:
  1. FastAPI route calls `InventoryService.get_item(id=42)`.
  2. Service checks Redis cache for key `item:42`.
  3. Cache miss triggers database `SELECT` from `inventory_items`.
  4. On success, caches result in Redis with TTL.
  5. Response returns the item data.

### Example: Update inventory quantity

- **Request**:
  - Method: `PUT /items/{id}`
  - Body: `{ "quantity": 120 }`

- **Flow**:
  1. Route validates payload, calls service.
  2. Service executes SQL `UPDATE` on `inventory_items`.
  3. Logs change in `inventory_logs`.
  4. Invalidates cache keys (`item:42`, `inventory_count`).

---

## ASCII Component Diagram

+------------------------+             +-------------------------+
|   FastAPI Application  |  HTTP Req   |     Redis Cache         |
|  (routes.py, schemas)  | --------->  |  (redis-py client)      |
+------------------------+             +-------------------------+
           |                                    |
           |                                    |
           v                                    v
+--------------------------------------------------------------+
|                   Services Layer                              |
|   (inventory_service.py)                                       |
| - create_item()                                              |
| - get_item()                                                 |
| - update_item()                                              |
| - delete_item()                                              |
+--------------------------------------------------------------+
           |                                    |
           |                                    |
           v                                    v
+--------------------------------------------------------------+
|                      Data Layer                                |
|  (asyncpg/SQLModel ORM for PostgreSQL)                        |
|  Tables: inventory_items, inventory_logs                     |
+--------------------------------------------------------------+

---

## Configuration & Environment Variables

- **Database URL**: `DATABASE_URL=postgresql+asyncpg://user:password@host:5432/inventory_db`
- **Redis URL**: `REDIS_URL=redis://localhost:6379`
- **App port**: `APP_PORT=8000`
- **Secrets/Keys**: stored securely via environment variables, read at startup

---

## Development & Deployment Commands (Makefile)

- **Run tests**: `make test` (uses pytest, ensures test_*.py files in `tests/`)
- **Start server**: `make run` (runs `uvicorn main:app --reload`)
- **Initialize database**: `make db-init` (runs alembic or pytest fixtures)
- **Clear cache**: `make cache-clear`

---

## Testing Strategy

- Write pytest-based tests for API endpoints in `tests/` directory.
- Use dependency overrides to mock Redis and PostgreSQL during tests.
- Cover edge cases including missing fields, invalid IDs, cache invalidation, and database errors.

---

## README & Documentation

- API endpoints detailed with request/response schemas
- Usage instructions with `uvicorn` commands
- Environment variables management
- Testing instructions with `pytest`

---

**This architecture ensures modularity, performance, and security, with data integrity via PostgreSQL, performance gains via Redis, and a robust async web framework with FastAPI.**