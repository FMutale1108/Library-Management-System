from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Route: Home Page
@app.route('/')
def home():
    return render_template('home.html')

# Route: Available Books Page
@app.route('/available')
def available_books():
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    cursor.execute("SELECT title, author, image FROM books")
    books = cursor.fetchall()
    conn.close()
    return render_template('available_books.html', books=books)

# Route: Borrow Book
@app.route('/borrow', methods=['POST'])
def borrow_book():
    title = request.form['title']
    user = request.form['user']

    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO borrowed_books (title, user) VALUES (?, ?)", (title, user))
    conn.commit()
    conn.close()
    return redirect('/available')

if __name__ == '__main__':
    app.run(debug=True)