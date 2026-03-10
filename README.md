# 🍽 ListOfMeals

ListOfMeals is a simple Flask web application that allows users to store, view, edit, and delete meals along with their ingredients and recipes.

This project was built as a personal tool to keep a running list of meal ideas for quick inspiration and easy recipe access.

---

## Features

- Add meals with ingredients and recipe instructions
- View a list of all saved meals
- View detailed meal information
- Edit existing meals
- Delete meals
- Persistent storage using SQLite

---

## Tech Stack

Backend
- Python
- Flask

Database
- SQLite

Frontend
- HTML
- CSS
- Jinja Templates

---

## Project Structure

```
ListOfMeals
│
├── app.py
├── meals.db
├── templates
│   ├── index.html
│   ├── add_meal.html
│   ├── edit_meal.html
│   └── meal_details.html
│
├── static
│   └── style.css
│
└── README.md
```

---

## How to Run the Project

Clone the repository

```
git clone https://github.com/YOUR_USERNAME/ListOfMeals.git
```

Navigate to the project folder

```
cd ListOfMeals
```

Create a virtual environment

```
python -m venv venv
```

Activate the virtual environment

Windows
```
venv\Scripts\activate
```

Mac / Linux
```
source venv/bin/activate
```

Install dependencies

```
pip install flask
```

Run the application

```
python app.py
```

Open in your browser

```
http://127.0.0.1:5000
```

---

## Purpose

This project was built to practice full-stack development concepts including:

- Flask routing
- Handling form submissions
- CRUD operations
- Working with SQLite databases
- Organizing templates and static files
- Building a clean UI with CSS

---

## Future Improvements

Possible future upgrades:

- Meal search functionality
- Meal categories
- Ingredient tagging
- Grocery list generation
- User accounts
- Improved UI layout

---

## Author

Kaleb Mallory  
Software Engineering Student  
University of Nebraska Omaha
