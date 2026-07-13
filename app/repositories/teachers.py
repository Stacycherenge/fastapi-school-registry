from database import get_connection


def add_teacher(name, age, subject, country, id_number):
    with get_connection() as connection:
        connection.execute(
            'INSERT INTO teachers (name, age, subject, country, id_number) VALUES (?,?,?,?,?)',
            (name, age, subject, country, id_number),
        )

def get_teachers():
    with get_connection() as connection:
        cursor = connection.execute('SELECT * FROM teachers')
        return [dict(row) for row in cursor.fetchall()]

def get_teacher_by_id(teacher_id):
    with get_connection() as connection:
        row = connection.execute('SELECT * FROM teachers WHERE id = ?', (teacher_id,)).fetchone()
        return dict(row) if row else None

def update_teacher(teacher_id, name, age, subject, country, id_number):
    with get_connection() as connection:
        connection.execute(
            '''UPDATE teachers
               SET name=?, age=?, email=?, country=?, id_number=? 
               WHERE id=?''',
            (name, age, subject, country, id_number, teacher_id)
        )

def delete_teacher(teacher_id):
    with get_connection() as connection:
        connection.execute('DELETE FROM teachers WHERE id=?', (teacher_id,))



