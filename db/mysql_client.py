import pymysql
from pymysql.cursors import DictCursor
from contextlib import contextmanager
from typing import Any, Dict, List, Optional


class MySQLClient:
    """MySQL database client for API test verification.

    Provides connection management and common query operations
    for validating API responses against database records.

    Usage:
        # Initialize with config
        db = MySQLClient(host="localhost", port=3306, user="test_user",
                         password="test_password", database="api_test_db")

        # Query data
        rows = db.fetch_all("SELECT * FROM activities WHERE activity_county = %s", ("A",))

        # Single record
        row = db.fetch_one("SELECT * FROM activities WHERE activity_id = %s", ("ACT-001",))

        # Insert / Update / Delete
        affected = db.execute("INSERT INTO activities (...) VALUES (...)", params)

        # Use context manager for transaction
        with db.transaction() as cursor:
            cursor.execute("INSERT INTO ...", params)
            cursor.execute("UPDATE ...", params)
    """

    def __init__(
        self,
        host: str = "localhost",
        port: int = 3306,
        user: str = "test_user",
        password: str = "test_password",
        database: str = "api_test_db",
        charset: str = "utf8mb4",
        connect_timeout: int = 10,
    ):
        self._config = {
            "host": host,
            "port": port,
            "user": user,
            "password": password,
            "database": database,
            "charset": charset,
            "connect_timeout": connect_timeout,
            "cursorclass": DictCursor,
        }
        self._connection: Optional[pymysql.Connection] = None

    def _get_connection(self) -> pymysql.Connection:
        """Get or create a database connection.

        Returns:
            pymysql.Connection: Active database connection.
        """
        if self._connection is None or not self._connection.open:
            self._connection = pymysql.connect(**self._config)
        return self._connection

    def close(self):
        """Close the database connection."""
        if self._connection and self._connection.open:
            self._connection.close()
            self._connection = None

    @contextmanager
    def transaction(self):
        """Context manager for database transactions.

        Automatically commits on success, rolls back on failure.

        Yields:
            pymysql.cursors.DictCursor: Database cursor.

        Example:
            with db.transaction() as cursor:
                cursor.execute("INSERT INTO ...", params)
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        try:
            yield cursor
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()

    def execute(self, sql: str, params: Any = None, params_list: List[tuple] = None) -> int:
        """Execute a single SQL statement (INSERT, UPDATE, DELETE).

        Args:
            sql (str): SQL statement with %s placeholders.
            params (Any, optional): Parameters for the SQL statement.
            params_list (List[tuple], optional): List of parameter tuples.

        Returns:
            int: Number of affected rows.
        """
        with self.transaction() as cursor:
            if params_list:
                affected_rows = cursor.executemany(sql, params_list)
            else:
                affected_rows = cursor.execute(sql, params)
            return affected_rows

    def fetch(self, sql: str, params: Any = None, fetch_all: bool = False) -> Optional[Dict]:
        """Fetch a single row from the database.

        Args:
            sql (str): SQL query with %s placeholders.
            params (Any, optional): Parameters for the SQL query.
            fetch_all (bool, optional): Whether to fetch all rows.

        Returns:
            Optional[Dict]: A dictionary representing the row, or None.
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(sql, params)
            if fetch_all:
                return cursor.fetchall()
            else:
                return cursor.fetchone()
        finally:
            cursor.close()

    def count(self, table: str, where: str = None, params: Any = None) -> int:
        """Get the count of rows in a table with optional WHERE clause.

        Args:
            table (str): Table name.
            where (str, optional): WHERE clause (without 'WHERE' keyword).
            params (Any, optional): Parameters for the WHERE clause.

        Returns:
            int: Number of matching rows.
        """
        sql = f"SELECT COUNT(*) AS cnt FROM {table}"
        if where:
            sql += f" WHERE {where}"
        result = self.fetch(sql, params, fetch_all=False)
        return result["cnt"] if result else 0

    def truncate(self, table: str):
        """Truncate a table (delete all rows).

        Args:
            table (str): Table name to truncate.
        """
        self.execute(f"TRUNCATE TABLE {table}")

    def __enter__(self):
        """Support usage as context manager."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Close connection when exiting context manager."""
        self.close()
        return False

    def __del__(self):
        """Ensure connection is closed on garbage collection."""
        self.close()
