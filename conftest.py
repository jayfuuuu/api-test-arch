import pytest

from api.i_sport.i_sport_api import ISportAPI
from db.config import MySQLConfig
from db.mysql_client import MySQLClient
from db.i_sport.i_sport_sql import ISportSQL


@pytest.fixture(scope="session")
def mysql_client():
    """Create a MySQLClient instance for the test session."""
    client = MySQLClient(
        host=MySQLConfig.HOST,
        port=MySQLConfig.PORT,
        user=MySQLConfig.USER,
        password=MySQLConfig.PASSWORD,
        database=MySQLConfig.DATABASE,
        charset=MySQLConfig.CHARSET,
    )
    yield client
    client.close()


@pytest.fixture(scope="session")
def i_sport_api():
    """Create a ISportAPI instance for the test session."""
    yield ISportAPI()


@pytest.fixture(scope="session")
def i_sport_db(mysql_client):
    """Create a ISportSQL instance for the test session."""
    yield ISportSQL(db=mysql_client)
