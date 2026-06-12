# inventory-system

A FastAPI inventory management system built with PostgreSQL and Redis, providing a scalable and efficient platform for tracking inventory data.

## Description

inventory-system is a web application designed to streamline inventory management operations. Built with FastAPI, it leverages PostgreSQL for persistent storage and Redis for caching and real-time updates. The project follows layered architecture, separating concerns into routes, services, and models, and incorporates test-driven development principles with pytest.

## Tech Stack

- Python 3.x
- FastAPI
- PostgreSQL
- Redis
- SQLAlchemy
- Alembic
- pytest
- Docker (for containerization)
- Makefile (for common dev tasks)

## Folder Structure

inventory-system/
│
├── app/
│   ├── api/                  # API route definitions
│   │   ├── __init__.py
│   │   └── inventory.py
│   ├── core/                 # Configuration and settings
│   │   ├── __init__.py
│   │   └── config.py
│   ├── db/                   # Database connection and models
│   │   ├── __init__.py
│   │   ├── models.py
│   │   └── session.py
│   ├── services/             # Business logic
│   │   ├── __init__.py
│   │   └── inventory_service.py
│   ├── tests/                # Tests
│   │   ├── __init__.py
│   │   └── test_inventory.py
│   ├── main.py               # Application entry point
│   └── utils/                # Utility functions
│       └── cache.py
│
├── Dockerfile
├── docker-compose.yml
├── Makefile
├── README.md
└── requirements.txt

## How to Run Locally

1. **Clone the repository:**

git clone https://github.com/yourusername/inventory-system.git
cd inventory-system

2. **Create a virtual environment and install dependencies:**

python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
pip install -r requirements.txt

3. **Configure environment variables:**

Create a `.env` file in the root directory with the following variables (see below).

4. **Start services with Docker Compose:**

make up

This will build and run PostgreSQL, Redis, and the FastAPI app.

5. **Access the application:**

Open your browser and navigate to [http://localhost:8000](http://localhost:8000)

## Environment Variables

Create a `.env` file in the root directory with the following variables:

- `DATABASE_URL`: Connection string for PostgreSQL (e.g., `postgresql://user:password@localhost:5432/inventory`)
- `REDIS_URL`: Redis server URL (e.g., `redis://localhost:6379`)
- `API_PREFIX`: (Optional) Prefix for API routes (default: `/api`)

Ensure these variables are loaded by your application (e.g., via `python-dotenv` or environment setting).

## Contributing

Contributions are welcome!  
Please follow these steps:

1. Fork the repository.
2. Create a feature branch: `git checkout -b feature/YourFeature`.
3. Make your changes.
4. Write tests for your changes.
5. Run tests to verify: `pytest`.
6. Push to the branch: `git push origin feature/YourFeature`.
7. Open a pull request.

Please ensure code follows the existing style and includes appropriate tests.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.