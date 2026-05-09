import duckdb
import os

class SQLEngine:
    def __init__(self, data_dir="app/data"):
        self.conn = duckdb.connect()
        self._load_tables(data_dir)

    def _load_tables(self, data_dir):

        # 🔥 AUTO LOAD ALL CSV FILES
        for filename in os.listdir(data_dir):

            if filename.endswith(".csv"):
                table = filename.replace(".csv", "")
                path = os.path.join(data_dir, filename)

                print(f"Loading table: {table}")

                self.conn.execute(
                    f"""
                    CREATE OR REPLACE TABLE {table}
                    AS SELECT * FROM read_csv_auto('{path}')
                    """
                )

    def run(self, sql: str):
        return self.conn.execute(sql).df()