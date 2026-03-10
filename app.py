from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

#database 
def init_db():
    conn = sqlite3.connect("meals.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS meals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            ingredients TEXT NOT NULL,
            recipe TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

# Adding a Route to the home page
@app.route("/")
def home():
    conn = sqlite3.connect("meals.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM meals")
    meals = cursor.fetchall()

    conn.close()

    return render_template("index.html", meals=meals)

# Adding a route to the add meal page
@app.route("/add-meal", methods=["GET", "POST"])
def add_meal():
    if request.method == "POST":
        meal_name = request.form["name"]
        ingredients = request.form["ingredients"]
        recipe = request.form["recipe"]

        conn = sqlite3.connect("meals.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO meals (name, ingredients, recipe) VALUES (?, ?, ?)",
            (meal_name, ingredients, recipe)
        )

        conn.commit()
        conn.close()

        return redirect(url_for("home"))
    
    return render_template("add_meal.html")

@app.route("/meal/<int:meal_id>")
def meal_details(meal_id):
    conn = sqlite3.connect("meals.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM meals WHERE id = ?", (meal_id,))
    meal = cursor.fetchone()

    conn.close()

    return render_template("meal_details.html", meal=meal)

@app.route("/delete-meal/<int:meal_id>", methods=["POST"])
def delete_meal(meal_id):
    conn = sqlite3.connect("meals.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM meals WHERE id = ?", (meal_id,))

    conn.commit()
    conn.close()

    return redirect(url_for("home"))

@app.route("/edit-meal/<int:meal_id>", methods=["GET", "POST"])
def edit_meal(meal_id):
    conn = sqlite3.connect("meals.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    if request.method == "POST":
        meal_name = request.form["name"]
        ingredients = request.form["ingredients"]
        recipe = request.form["recipe"]

        cursor.execute(
            "UPDATE meals SET name = ?, ingredients = ?, recipe = ? WHERE id = ?",
            (meal_name, ingredients, recipe, meal_id)
        )

        conn.commit()
        conn.close()

        return redirect(url_for("home"))

    cursor.execute("SELECT * FROM meals WHERE id = ?", (meal_id,))
    meal = cursor.fetchone()
    conn.close()

    return render_template("edit_meal.html", meal=meal)

init_db()

if __name__ == "__main__":
    app.run(debug=True)
