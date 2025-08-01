from flask import Flask, render_template, request, redirect
import sqlite3

app=Flask(__name__)

@app.route('/')
def index():
    conn=sqlite3.connect('todo.db')
    c=conn.cursor()
    c.execute('SELECT * FROM tasks')
    tasks=c.fetchall()
    conn.close()
    return render_template('todo.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add():
    task=request.form['task']
    conn=sqlite3.connect('todo.db')
    c=conn.cursor()
    c.execute('INSERT INTO tasks (task) VALUES (?)', (task,))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/delete/<int:task_id>')
def delete(task_id):
    conn=sqlite3.connect('todo.db')
    c=conn.cursor()
    c.execute('DELETE FROM tasks WHERE id=?', (task_id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__=='__main__':
    app.run(debug=True)


