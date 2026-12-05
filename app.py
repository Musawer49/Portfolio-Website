from flask import Flask, render_template

app = Flask(__name__)

# Fill in one dict per project. Leave demo_url as None until the demo exists.
PROJECTS = [
    {
        "slug": "project-one",
        "name": "Personal Expense Tracker",
        "tagline": "It tracks your personal expenses",
        "problem": "Spending written in different places can't be totalled, compared or charted without doing it by hand.",
        "input": {"title": "Expense entries", "note": "Amount, category, description and date typed into the form"},
        "process": {"title": "Save and compare", "note": "Python stores entries in JSON files and checks spending against the monthly budget"},
        "output": {"title": "Budget summary and charts", "note": "Expense list, totals, remaining budget, and monthly and category charts"},
        "stack": "[Python, libraries]",
        "time_saved": "[X hrs → Y sec]",
        "demo_label": "[Live, sample data]",
        "demo_url": None,
        "image": "expense-tracker.png",
        "image_alt": "Describe what the screenshot shows, e.g. the main window with the expense list and budget summary",
        "github_url": "https://github.com/Musawer49/Portfolio-Website",
    },
]

@app.route("/")
def index():
    return render_template("index.html", projects=PROJECTS)

if __name__ == "__main__":
    app.run(debug=True)