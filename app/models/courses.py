from database import get_connection
 
def create_table():
    with get_connection() as connection:
        connection.execute('''CREATE TABLE IF NOT EXISTS courses(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        course_number INTEGER NOT NULL,
        trainer TEXT NOT NULL,
        course_group INTEGER NOT NULL,
        status TEXT NOT NULL
        )''')