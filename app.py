from flask import Flask,render_template

app = Flask(__name__)


@app.route('/')
def home():
<<<<<<< HEAD
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contributors')
def contributors():
    return render_template('contributors.html')

@app.route('/admin')
def admin():
    return render_template('admin.html')

@app.route('/authors')
def authors():
    return render_template('authors.html')

@app.route('/author')
def author():
    return render_template('author.html')

@app.route('/crossword')
def crossword():
    return render_template('crossword.html')

@app.route('/genre')
def genre():
    return render_template('genre.html')

@app.route('/login')
def login():
    return render_template('login.html')


@app.route('/register')
def register():
    return render_template('register.html')


@app.route('/puzzles')
def puzzles():
    return render_template('puzzles.html')

@app.route('/wordle')
def wordle():
    return render_template('wordle.html')

=======
    return render_template('home.html')
>>>>>>> c2f61dff13baf4a348b9a89b9dd24d8e1f5eec3a


if __name__ == '_main_':
    app.run(debug=True)

