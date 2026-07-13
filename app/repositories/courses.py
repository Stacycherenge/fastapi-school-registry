from database import get_connection


def add_course(name, course_number, trainer, course_group, status):
    with get_connection() as connection:
        connection.execute(
            'INSERT INTO courses (name, course_number, trainer, course_group, status) VALUES (?,?,?,?,?)',
            (name, course_number, trainer, course_group, status),
        )

def get_courses():
    with get_connection() as connection:
        cursor = connection.execute('SELECT * FROM courses')
        return [dict(row) for row in cursor.fetchall()]

def get_course_by_id(course_id):
    with get_connection() as connection:
        row = connection.execute('SELECT * FROM courses WHERE id = ?', (course_id,)).fetchone()
        return dict(row) if row else None

def update_course(course_id, name, course_number, trainer, course_group, status):
    with get_connection() as connection:
        connection.execute(
            '''UPDATE courses 
               SET name=?, course_number=?, trainer=?, course_group=?, status=? 
               WHERE id=?''',
            (name, course_number, trainer, course_group, status, course_id)
        )

def delete_course(course_id):
    with get_connection() as connection:
        connection.execute('DELETE FROM courses WHERE id=?', (course_id,))