# PostgreSQL Lab Tests Database Connection

This project provides a Python module for connecting to a PostgreSQL database and executing SELECT queries on a `labtests` table.

## Features

- Secure database connection management
- Multiple query methods for the `labtests` table
- Environment variable support for configuration
- Error handling and connection cleanup
- Parameterized queries to prevent SQL injection

## Installation

1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up your database configuration:
   ```bash
   cp .env.example .env
   # Edit .env with your actual database credentials
   ```

## Configuration

The application supports configuration through environment variables or direct parameters:

### Environment Variables
- `DB_HOST`: Database host (default: localhost)
- `DB_PORT`: Database port (default: 5432)
- `DB_NAME`: Database name
- `DB_USER`: Database username
- `DB_PASSWORD`: Database password

### Direct Parameters
You can also pass connection parameters directly to the `PostgreSQLConnection` constructor:

```python
db = PostgreSQLConnection(
    host='localhost',
    port='5432',
    database='mydb',
    user='myuser',
    password='mypassword'
)
```

## Usage

### Basic Usage

```python
from db_connection import PostgreSQLConnection

# Initialize connection
db = PostgreSQLConnection()

# Connect to database
if db.connect():
    try:
        # Select all lab tests
        all_tests = db.select_all_labtests()
        print(f"Found {len(all_tests)} lab tests")
        
        # Select specific test by ID
        test = db.select_labtests_by_id(1)
        print(test)
        
        # Select limited number of tests
        recent_tests = db.select_labtests_with_limit(10)
        print(recent_tests)
        
    finally:
        db.disconnect()
```

### Available Methods

#### `select_all_labtests()`
Retrieve all records from the labtests table.

```python
all_tests = db.select_all_labtests()
```

#### `select_labtests_by_id(test_id)`
Retrieve a specific lab test by its ID.

```python
test = db.select_labtests_by_id(123)
```

#### `select_labtests_by_date_range(start_date, end_date)`
Retrieve lab tests within a specific date range.

```python
tests = db.select_labtests_by_date_range('2024-01-01', '2024-01-31')
```

#### `select_labtests_with_limit(limit)`
Retrieve a limited number of lab tests.

```python
recent_tests = db.select_labtests_with_limit(5)
```

#### `execute_query(query, params)`
Execute a custom SELECT query with optional parameters.

```python
custom_results = db.execute_query(
    "SELECT * FROM labtests WHERE status = %s",
    ('completed',)
)
```

## Running the Example

To run the example code:

```bash
python db_connection.py
```

Make sure your database is running and the `labtests` table exists.

## Database Table Structure

The code assumes a `labtests` table exists in your PostgreSQL database. Here's an example table structure:

```sql
CREATE TABLE labtests (
    id SERIAL PRIMARY KEY,
    test_name VARCHAR(100) NOT NULL,
    test_date DATE NOT NULL,
    patient_id INTEGER,
    result_value DECIMAL(10,2),
    units VARCHAR(20),
    reference_range VARCHAR(50),
    status VARCHAR(20) DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Error Handling

The module includes comprehensive error handling:
- Connection failures are caught and reported
- Query execution errors are handled gracefully
- Database connections are properly closed in all scenarios

## Security Notes

- Uses parameterized queries to prevent SQL injection
- Supports environment variables for sensitive credentials
- Includes proper connection cleanup

## Dependencies

- `psycopg2-binary`: PostgreSQL adapter for Python

## License

This project is provided as-is for educational and development purposes.
