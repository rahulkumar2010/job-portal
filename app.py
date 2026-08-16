from flask import Flask, render_template, request, redirect, session, url_for
import sqlite3

app = Flask(__name__)
app.secret_key = "secret123"

def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        db = get_db()
        cur = db.cursor()
        cur.execute("SELECT * FROM users WHERE email=? AND password=?", (email, password))
        user = cur.fetchone()

        if user:
            session["user"] = user["name"]
            return redirect("/dashboard")

    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        db = get_db()
        cur = db.cursor()
        cur.execute(
            "INSERT INTO users (name,email,password) VALUES (?,?,?)",
            (name, email, password),
        )
        db.commit()
        return redirect("/")

    return render_template("register.html")

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/")

    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT * FROM jobs")
    jobs = cur.fetchall()

    return render_template("dashboard.html", jobs=jobs)

@app.route("/add_job", methods=["GET", "POST"])
def add_job():
    if "user" not in session:
        return redirect("/")

    if request.method == "POST":
        title = request.form["title"]
        company = request.form["company"]
        location = request.form["location"]

        db = get_db()
        cur = db.cursor()
        cur.execute(
            "INSERT INTO jobs (title,company,location) VALUES (?,?,?)",
            (title, company, location),
        )
        db.commit()
        return redirect("/dashboard")

    return render_template("add_job.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

@app.route('/edit/<int:job_id>', methods=['GET', 'POST'])
def edit_job(job_id):
    db = sqlite3.connect('database.db')
    cur = db.cursor()

    if request.method == 'POST':
        title = request.form['title']
        company = request.form['company']
        cur.execute(
            "UPDATE jobs SET title=?, company=? WHERE id=?",
            (title, company, job_id)
        )
        db.commit()
        db.close()
        return redirect('/dashboard')

    cur.execute("SELECT * FROM jobs WHERE id=?", (job_id,))
    job = cur.fetchone()
    db.close()
    return render_template('edit_job.html', job=job)



















@app.route("/delete/<int:job_id>")
def delete_job(job_id):
    db = sqlite3.connect("database.db")
    cur = db.cursor()
    cur.execute("DELETE FROM jobs WHERE id = ?", (job_id,))
    db.commit()
    db.close()
    return redirect("/dashboard")


if __name__ == "__main__":
    app.run(debug=True)


















    app.run(debug=True)





