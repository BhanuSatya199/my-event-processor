import psycopg2
import os

class DBManager:
    def __init__(self):
        self.conn = psycopg2.connect(os.getenv("DATABASE_URL"))

    def get_order_status(self, order_id):
        with self.conn.cursor() as cur:
            cur.execute(
                "SELECT status FROM orders WHERE order_id=%s",
                (str(order_id),)
            )
            row = cur.fetchone()
            return row[0] if row else None

    def update_order_status(self, order_id, status):
        with self.conn.cursor() as cur:
            cur.execute(
                "UPDATE orders SET status=%s WHERE order_id=%s",
                (status, str(order_id))
            )
            self.conn.commit()
