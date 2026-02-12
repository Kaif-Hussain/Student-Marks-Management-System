from flask import Flask, render_template, request, redirect, url_for
import pandas as pd
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

CSV_FILE = "students.csv"


# -------------------- LOAD DATA SAFELY --------------------
def load_data():
    # If file does not exist, create it
    if not os.path.exists(CSV_FILE):
        df = pd.DataFrame(columns=["Roll", "Name", "Maths", "Physics", "CS"])
        df.to_csv(CSV_FILE, index=False)

    df = pd.read_csv(CSV_FILE)

    # Convert marks columns to nullable integer
    for col in ["Maths", "Physics", "CS"]:
        if col in df.columns:
            df[col] = df[col].astype("Int64")

    return df


# -------------------- HOME PAGE --------------------
@app.route("/")
def index():
    df = load_data()
    students = df.to_dict(orient="records")
    return render_template("index.html", students=students)


# -------------------- ADD STUDENT --------------------
@app.route("/add", methods=["POST"])
def add_student():
    df = load_data()

    # Get data from form
    roll = request.form.get("roll")
    name = request.form.get("name")

    maths = request.form.get("maths")
    physics = request.form.get("physics")
    cs = request.form.get("cs")

    # Safe conversion (important)
    new_row = {
            "Roll": int(request.form.get("roll")) if request.form.get("roll") else pd.NA,
            "Name": request.form.get("name"),
            "Maths": int(request.form.get("maths")) if request.form.get("maths") else pd.NA,
            "Physics": int(request.form.get("physics")) if request.form.get("physics") else pd.NA,
            "CS": int(request.form.get("cs")) if request.form.get("cs") else pd.NA
        }

    # Add row correctly
    df.loc[len(df)] = new_row

    # Save to CSV
    df.to_csv(CSV_FILE, index=False)

    return redirect(url_for("index"))


# -------------------- GENERATE GRAPH --------------------
@app.route("/graph")
def graph():
    df = load_data()

    # Calculate average marks (skip NaN automatically)
    avg_marks = df[["Maths", "Physics", "CS"]].mean()

    plt.figure()
    avg_marks.plot(kind="bar")
    plt.title("Average Marks of Students")
    plt.ylabel("Marks")
    plt.xlabel("Subjects")
    plt.tight_layout()

    # Ensure static folder exists
    if not os.path.exists("static"):
        os.mkdir("static")

    plt.savefig("static/graph.png")
    plt.close()

    return redirect(url_for("index"))


# -------------------- RUN APP --------------------
if __name__ == "__main__":
    app.run(debug=True)
