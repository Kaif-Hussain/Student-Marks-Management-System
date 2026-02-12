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
# Gesture Controlled Lighting Interface

A Computer Vision application that uses hand tracking to simulate a brightness control interface. Built with **OpenCV** and **MediaPipe**, this project detects hand landmarks in real-time and maps the gesture distance to a virtual brightness level.

## 🧠 How It Works

* **Hand Tracking:** Uses `MediaPipe Hands` to detect the user's hand landmarks.
* **Gesture Logic:** Calculates the Euclidean distance between the **Wrist** (Landmark 0) and the **Middle Finger Tip** (Landmark 12).
* **Interaction:**
    * **Open Hand / Stretch:** Increases brightness (approaching 100%).
    * **Closed Hand / Fist:** Decreases brightness (approaching 0%).
* **GUI:** Displays the live feed and brightness percentage using `Tkinter`.

## 🛠️ Tech Stack

* **Python 3**
* **OpenCV** (Video Capture & Processing)
* **MediaPipe** (Hand Landmark Detection)
* **Tkinter** (GUI Window)
* **NumPy** (Math operations)

## 📦 Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/yourusername/gesture-control.git](https://github.com/yourusername/gesture-control.git)
    cd gesture-control
    ```

2.  **Install dependencies:**
    ```bash
    pip install opencv-python mediapipe pillow numpy
    ```

## ▶️ Usage

1.  **Run the script:**
    ```bash
    python kaif.py
    ```

2.  **Control:**
    * Ensure your webcam is active.
    * Move your hand in front of the camera.
    * Flex your wrist and middle finger to change the brightness value displayed on the screen.

## 👤 Author

**Kaif Hussain**
*Aspiring Robotics & Embedded Systems Engineer*
