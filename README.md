# API Test Automation Demo

> A sample API testing framework with pytest, featuring MySQL database verification via Docker.

## Architecture

```
.
├── api/                          # API client layer
│   ├── base_api.py               # Base API class (request, retry, debug print)
│   ├── config.py                 # API endpoint configuration
│   └── i_sport/                  # iSport API module
│       ├── constant.py           # Enums (ERROR_CODE, COUNTRY, ACTIVITY_TYPE)
│       └── i_sport_api.py        # iSport API client
├── db/                           # Database layer
│   ├── config.py                 # MySQL connection configuration
│   ├── mysql_client.py           # MySQL client (fetch, execute, transaction)
│   └── i_sport/                  # iSport SQL module
│       └── i_sport_sql.py        # iSport DB query class
├── docker/                       # Docker configuration
│   └── mysql/
│       ├── docker-compose.yml    # MySQL container setup
│       └── init/
│           └── init.sql          # DB schema & sample data
├── tests/                        # Test cases
│   └── test_i_sport/
│       └── test_i_sport.py       # iSport API + DB verification tests
├── test_data/                    # Test data (parametrize)
│   └── i_sport/
│       └── data_i_sport.json     # Test parameters for iSport
├── utils/                        # Utility modules
│   └── time.py                   # Time helper (relative time calculation)
├── conftest.py                   # Pytest fixtures (API, DB, SQL instances)
├── pytest.ini                    # Pytest configuration
└── requirements.txt              # Python dependencies
```

## Prerequisites

- Python 3.9+
- Docker & Docker Compose

## Getting Started

### 1. Start MySQL Database

```bash
cd docker/mysql
docker-compose up -d
```

Wait a few seconds for MySQL to initialize. The `init.sql` script will automatically create the `activities` table and insert sample data.

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Tests

```bash
pytest -v -s
```

### 4. Stop MySQL Database

```bash
cd docker/mysql
docker-compose down       # Keep data
docker-compose down -v    # Remove data (re-init on next start)
```

## Key Components

### API Layer (`api/`)

- **`BaseAPI`** — Base class with `send_request()` and `send_request_for_json()` (auto-retry on JSON decode failure).
- **`ISportAPI`** — iSport platform API client, inherits `BaseAPI`.

### Database Layer (`db/`)

- **`MySQLClient`** — Generic MySQL client supporting `fetch()`, `execute()`, `count()`, `transaction()` context manager.
- **`ISportSQL`** — iSport-specific SQL queries for test data verification.

### Test Flow

1. Send API request via `ISportAPI`
2. Validate response structure and data
3. Cross-verify API response against MySQL database records

## MySQL Configuration

| Setting  | Value          |
|----------|----------------|
| Host     | `localhost`    |
| Port     | `3306`         |
| User     | `test_user`    |
| Password | `test_password`|
| Database | `api_test_db`  |
