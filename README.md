# Quizzler – Python GUI Quiz App

This Python project is a GUI-based quiz application built using Tkinter. It presents multiple-choice True/False questions, tracks the user’s score, and provides instant visual feedback. The quiz logic is handled through a separate `QuizBrain` class, making the system modular and easy to extend.

---

## 📌 Features

- Interactive True/False quiz interface
- Score tracking system
- Instant feedback (green/red screen effect)
- Question navigation system
- End-of-quiz detection
- Modular design using separate quiz logic class

---

## 🛠 Technologies Used

- Python 3
- Tkinter GUI Library
- Object-Oriented Programming

---

## 📂 Project Structure

```text
Project/
│
├── main.py
├── quiz_brain.py
├── images/
│   ├── true.png
│   └── false.png
└── README.md


▶️ How It Works
Loads questions from QuizBrain class.
Displays each question on GUI canvas.
User selects True or False.
App checks answer and updates score.
Provides color feedback (green = correct, red = wrong).
Moves to next question automatically.


🚀 How to Run
python main.py
