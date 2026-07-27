import sqlite3


class Database:

    def __init__(self):

        self.connection = sqlite3.connect(
            "traffic_system.db",
            check_same_thread=False
        )

        self.cursor = self.connection.cursor()

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS traffic_history(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            road TEXT,

            vehicles INTEGER,

            congestion TEXT,

            signal TEXT,

            emergency INTEGER,

            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP

        )
        """)

        self.connection.commit()

    def save(self, roads):

        for road in roads:

            self.cursor.execute("""

            INSERT INTO traffic_history
            (road, vehicles, congestion, signal, emergency)

            VALUES (?, ?, ?, ?, ?)

            """, (

                road.name,
                road.vehicle_count,
                road.congestion,
                road.signal,
                1 if road.emergency else 0

            ))

        self.connection.commit()

    def history(self):

        self.cursor.execute("""

        SELECT
        road,
        vehicles,
        congestion,
        signal,
        emergency,
        timestamp

        FROM traffic_history

        ORDER BY id DESC

        LIMIT 10

        """)

        return self.cursor.fetchall()