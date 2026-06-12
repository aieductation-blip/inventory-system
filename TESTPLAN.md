# TESTPLAN.md

## 1. Test Strategy
Our testing approach employs a layered testing methodology tailored for a FastAPI application with PostgreSQL and Redis. Unit tests will mock database and cache interactions, focusing on individual functions, models, and utility methods. Integration tests will verify API endpoints and database operations, ensuring proper data flow and validation. End-to-end (E2E) tests will simulate user workflows, testing the complete request-response cycle via the API in an environment close to production. We will leverage `pytest` and `httpx` for testing, use fixtures for consistent state, and ensure environment variables are set correctly for configurations. Tests will run in CI pipelines with isolated environments, using Docker for consistent setup if needed.

---

## 2. Test Levels

### Unit Tests
- **Model Validation Functions:**
  - `InventoryItemModel.validate_price()`: Ensure price > 0
  - Example:
    ```python
    def test_validate_price_positive():
        item = InventoryItemModel(name='Test Item', quantity=10, price=100.0)
        assert item.validate_price() is True
    ```
- **Service Functions:**
  - `calculate_restock_threshold()`: Verify threshold calculation logic.
  - Example:
    ```python
    def test_calculate_restock_threshold():
        assert calculate_restock_threshold(100, 0.2) == 20
    ```

### Integration Tests
- **API Endpoints:**
  - `GET /items`: Confirm list returns all items with correct schema.
  - `POST /items`: Create a new item, check status 201 and response content.
  - `PUT /items/{item_id}`: Update an existing item, verify status 200.
  - `DELETE /items/{item_id}`: Remove item, status 204.
- **Database Operations:**
  - Insert, retrieve, and delete test items directly in PostgreSQL using SQLAlchemy ORM sessions during tests to verify persistence layer.

### E2E Tests
- **Workflow:**
  1. Register a new item (`POST /items`)
  2. Retrieve the list (`GET /items`)
  3. Update the item (`PUT /items/{item_id}`)
  4. Delete the item (`DELETE /items/{item_id}`)
- Verify each step's success and data integrity, mimicking real user interactions via API.

---

## 3. Test Cases Table

| ID  | Test Case                                                        | Type         | Priority | Expected Result                                                   |
|-----|------------------------------------------------------------------|--------------|----------|-------------------------------------------------------------------|
| TC-01 | GET /items returns status 200 and JSON list of items             | API        | High     | List of items with correct schema and status 200                  |
| TC-02 | POST /items creates new item, status 201, data matches input     | API        | High     | New item saved in DB, response contains correct fields           |
| TC-03 | GET /items/{id} returns the correct item, status 200             | API        | High     | Correct item data matching DB record                              |
| TC-04 | PUT /items/{id} updates item, returns status 200 and updated data| API        | High     | Item updated in DB, response contains new data                    |
| TC-05 | DELETE /items/{id} deletes the item, status 204                  | API        | Medium   | Item removed from DB, subsequent GET returns 404                |
| TC-06 | Test model validation rejects negative price                      | Unit       | High     | Validation raises an exception or returns false                   |
| TC-07 | Verify Redis cache TTL for inventory count                        | Integration| Medium   | Cache stores data with TTL, data invalidates after TTL          |
| TC-08 | Check environment variable loading for DB connection strings      | Setup      | High     | Application connects successfully with correct ENV vars         |
| TC-09 | End-to-end, create, update, delete item sequence success        | E2E        | High     | Workflow completes with data integrity and proper responses     |
| TC-10 | Concurrent POST requests do not create duplicate entries       | Load       | Medium   | Database maintains data consistency, no duplicates              |

---

## 4. Edge Cases
1. Create an item with a quantity of 0, ensure creation is allowed if business logic permits.
2. Attempt to retrieve an item with a non-existent ID, expect 404.
3. Send malformed JSON payload to `/items`, verify 422 validation error.
4. Update an item with extremely large values for quantity and price, verify database constraints.
5. Delete an item that is referenced elsewhere or has related records, verify cascade or error handling.

---

## 5. Test Data Requirements
- Fixture data for creating inventory items:
  - `{"name": "Test Item A", "quantity": 100, "price": 29.99}`
  - `{"name": "Test Item B", "quantity": 0, "price": 50.00}`
- Sample user credentials if authentication is involved (if planned):
  - `testuser`, `testpass`
- Redis cache keys for inventory counts:
  - `inventory_count:total`
  - `inventory_count:items`

Use `pytest` fixtures to set up and clean test database and Redis cache before each test run.

---

## 6. Tools & Setup

### Tools
- **pytest**: `pip install pytest`
- **httpx** (for async HTTP requests in tests): `pip install httpx`
- **pytest-asyncio**: for async test support: `pip install pytest-asyncio`
- **SQLAlchemy** ORM for database session mockups
- **FastAPI TestClient** for API testing: `from fastapi.testclient import TestClient`
- **redis-py** for Redis interactions during tests

### Setup Commands
pip install -r requirements.txt
pytest --maxfail=1 --disable-warnings -q

### Environment
- Use `.env.test` to set test database URL, Redis URL, and secrets.
- Set environment variables before tests:
export TEST_DB_URL=postgresql://user:password@localhost:5432/test_db
export REDIS_URL=redis://localhost:6379/0