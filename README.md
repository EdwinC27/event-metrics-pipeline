# Data Pipeline Project

A modular and containerized data pipeline system that processes events, validates data, and provides API endpoints for analytics.

## Table of Contents

- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Running the Project](#running-the-project)
- [API Endpoints](#api-endpoints)
- [Project Structure](#project-structure)
- [Technical Decisions](#technical-decisions)
- [Future Improvements](#future-improvements)

## Prerequisites

- Python 3.11+
- Docker (optional, for containerized deployment)
- pip package manager

## Installation

### Local Setup

1. Place your input file `events.json` in the project folder.

2. Create and activate a virtual environment:

```bash
python -m venv env
source env/bin/activate  # On Windows use: env\Scripts\activate
```

3. Install dependencies from `requirements.txt`:

```bash
pip install -r requirements.txt
```

### Required Dependencies

- FastAPI
- Uvicorn
- Pandas

## Running the Project

### Running Locally

Start the FastAPI server:

```bash
uvicorn endpoint:app --reload
```

Access the API endpoint:

```
http://127.0.0.1:8000/daily_stats?date=YYYY-MM-DD
```

### Running with Docker

1. Build the Docker image:

```bash
docker build -t python-pipeline .
```

2. Run the container:

```bash
docker run -p 8000:8000 python-pipeline
```

3. Access the API endpoint:

```
http://127.0.0.1:8000/daily_stats?date=YYYY-MM-DD
```

## API Endpoints

### Daily Statistics

Retrieve daily metrics for a specific date.

**Endpoint:** `GET /daily_stats`

**Parameters:**
- `date` (required): Date in format `YYYY-MM-DD`

**Example:**
```
GET http://127.0.0.1:8000/daily_stats?date=2026-04-07
```

## Project Structure

```
.
├── endpoint.py           # FastAPI application and routes
├── event_processor.py    # Event processing logic
├── validator.py          # Data validation rules
├── storage.py            # Data storage management (CSV)
├── pipeline.py           # Pipeline orchestration
├── events.json           # Input events data
├── daily_metrics.csv     # Output metrics storage
├── requirements.txt      # Python dependencies
├── Dockerfile            # Docker configuration
├── README.md             # This file
└── tests/                # Unit tests
    ├── __init__.py
    ├── test_event_processor.py
    └── test_validator.py
```

## Technical Decisions

- **Modular Design:** Split into separate classes/files for validation, processing, storage, API, and orchestration for maintainability and reusability.

- **CSV Storage:** Chosen for simplicity and portability. Can be easily exported and viewed.

- **Validation Rules:** Strict checks enforced for `user_id`, `timestamp`, `phone`, and event-specific properties.

- **Dockerization:** Provides reproducible environment and easy deployment across different systems.

- **Virtual Environment:** Isolates dependencies and ensures consistent setups across development and production.

- **FastAPI:** Selected for its asynchronous capabilities and ease of building RESTful APIs with automatic documentation.

- **Logging and Monitoring:** Basic logging implemented for observability and troubleshooting.

- **Configuration Management:** Use of environment variables and config files for flexible deployment settings.

## Future Improvements

- Replace CSV with a database (SQLite/PostgreSQL) for improved scalability and performance.
- Add comprehensive unit tests for all modules.
- Extend API with endpoints for monthly and user-level statistics.
- Add Docker Compose for easier multi-container orchestration.
- Implement CI/CD pipeline for automated testing and deployment.
- Add data backup and recovery mechanisms.
- Implement role-based access control for API endpoints.
