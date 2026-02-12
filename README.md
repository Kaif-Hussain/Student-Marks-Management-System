# Student Marks Management System

A simple web-based application built with **Flask** to manage student records and visualize class performance. This tool allows users to add student marks, view a data table, and generate performance graphs automatically.

## 🚀 Features

* **Add Student Records:** Simple form to input Roll Number, Name, and Marks (Maths, Physics, CS).
* **Data Persistence:** Automatically saves and retrieves data using a CSV backend (`students.csv`).
* **Data Visualization:** Generates a bar chart comparing average marks across subjects using Matplotlib.
* **Error Handling:** safely handles missing values using Pandas nullable integers.

## 🛠️ Tech Stack

* **Python 3**
* **Flask** (Web Framework)
* **Pandas** (Data Manipulation)
* **Matplotlib** (Plotting/Graphs)

## 📦 Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/yourusername/student-management.git](https://github.com/yourusername/student-management.git)
    cd student-management
    ```

2.  **Install dependencies:**
    ```bash
    pip install flask pandas matplotlib
    ```

## ▶️ Usage

1.  **Run the application:**
    ```bash
    python app.py
    ```

2.  **Open your browser:**
    Go to `http://127.0.0.1:5000/`

3.  **Interact:**
    * Add new students via the form.
    * Click "Show Graph" (or trigger the `/graph` route) to visualize class averages.

## 📂 Project Structure

```text
├── app.py              # Main Flask application
├── students.csv        # Data storage (auto-generated)
├── static/
│   └── graph.png       # Generated plot image
└── templates/
    └── index.html      # Frontend HTML template
 
