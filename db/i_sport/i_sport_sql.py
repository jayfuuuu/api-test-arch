

from db.mysql_client import MySQLClient


class ISportSQL:
    def __init__(self, db: MySQLClient):
        self.db = db

    def get_activities(self) -> list[dict]:
        sql = "SELECT * FROM activities ORDER BY created_at DESC;"
        return self.db.fetch(sql, fetch_all=True)

    def get_activity_by_type(self, activity_type: str) -> list[dict]:
        sql = "SELECT * FROM activities WHERE activity_type = %s ORDER BY created_at DESC;"
        return self.db.fetch(sql, activity_type, fetch_all=True)

    def get_activity_by_county(self, activity_county: str) -> list[dict]:
        sql = "SELECT * FROM activities WHERE activity_county = %s ORDER BY created_at DESC;"
        return self.db.fetch(sql, activity_county, fetch_all=True)

    def get_activity_by_date(self, activity_date: str) -> list[dict]:
        sql = "SELECT * FROM activities WHERE activity_date = %s ORDER BY created_at DESC;"
        return self.db.fetch(sql, activity_date, fetch_all=True)

    def get_activity_by_no(self, activity_no: str) -> list[dict]:
        sql = "SELECT * FROM activities WHERE activity_no = %s ORDER BY created_at DESC;"
        return self.db.fetch(sql, activity_no)
