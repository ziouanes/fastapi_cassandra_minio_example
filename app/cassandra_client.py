from cassandra.cluster import Cluster
from cassandra.auth import PlainTextAuthProvider

class CassandraClient:
    def __init__(self, contact_points=['cassandra'], port=9042):
        self.cluster = Cluster(contact_points, port=port)
        self.session = self.cluster.connect()

    def create_keyspace_and_table(self):
        self.session.execute("""
        CREATE KEYSPACE IF NOT EXISTS course_files
        WITH replication = {'class': 'SimpleStrategy', 'replication_factor': 1};
        """)
        self.session.set_keyspace('course_files')
        self.session.execute("""
        CREATE TABLE IF NOT EXISTS files (
            course_id text,
            filename text,
            PRIMARY KEY (course_id, filename)
        );
        """)

    def close(self):
        self.cluster.shutdown()
        self.session.shutdown()
