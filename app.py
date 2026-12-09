import os
import sqlite3
from flask import Flask, request, redirect, url_for, render_template

VERSION = '1.0'


def get_db(app):
    conn = sqlite3.connect(app.config['DATABASE'])
    conn.row_factory = sqlite3.Row
    return conn


def create_app(db_path=None):
    app = Flask(__name__)
    app.config['DATABASE'] = db_path or os.environ.get('DATABASE', 'students.db')

    with get_db(app) as conn:
        conn.execute(
            'CREATE TABLE IF NOT EXISTS students ('
            'id INTEGER PRIMARY KEY AUTOINCREMENT, '
            'name TEXT NOT NULL, email TEXT NOT NULL, department TEXT NOT NULL)'
        )

    @app.route('/')
    def index():
        q = request.args.get('q', '')
        with get_db(app) as conn:
            students = conn.execute(
                'SELECT * FROM students WHERE name LIKE ? ORDER BY id', ('%' + q + '%',)
            ).fetchall()
        return render_template('index.html', students=students, version=VERSION)

    @app.route('/add', methods=['POST'])
    def add():
        f = request.form
        with get_db(app) as conn:
            conn.execute(
                'INSERT INTO students (name, email, department) VALUES (?, ?, ?)',
                (f['name'], f['email'], f['department']),
            )
        return redirect(url_for('index'))

    @app.route('/edit/<int:sid>', methods=['GET', 'POST'])
    def edit(sid):
        with get_db(app) as conn:
            if request.method == 'POST':
                f = request.form
                conn.execute(
                    'UPDATE students SET name=?, email=?, department=? WHERE id=?',
                    (f['name'], f['email'], f['department'], sid),
                )
                return redirect(url_for('index'))
            student = conn.execute('SELECT * FROM students WHERE id=?', (sid,)).fetchone()
        if student is None:
            return 'Student not found', 404
        return render_template('edit.html', s=student)

    @app.route('/delete/<int:sid>', methods=['POST'])
    def delete(sid):
        with get_db(app) as conn:
            conn.execute('DELETE FROM students WHERE id=?', (sid,))
        return redirect(url_for('index'))

    return app


if __name__ == '__main__':
    create_app().run(host='0.0.0.0', port=5000, debug=True)
