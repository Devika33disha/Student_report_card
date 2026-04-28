# Student Report Card System

A simple yet meaningful OOP project built in Python to manage student marks and generate a clean report card.

While learning OOP, small projects make concepts easier to understand. The **Student Report Card System** is a beginner-friendly project that combines logic, structure, and validation in one place.

It focuses on taking student details, accepting subject-wise marks, validating the input, calculating results, and finally displaying a neat report card.

## Features

- Accepts student name and roll number.
- Takes marks for multiple subjects.
- Validates empty inputs.
- Rejects invalid marks like negative values, values above 100, or non-numeric input.
- Calculates total marks.
- Calculates percentage.
- Assigns grades based on performance.
- Displays a formatted report card.

## Concepts Used

This project is a small demonstration of important OOP concepts:

- **Class and Object** — used to represent a student.
- **Encapsulation** — student data and related methods are kept together inside one class.
- **Methods** — used for calculations like total, percentage, and grade.
- **Input Validation** — ensures the program handles invalid values properly.
- **Exception Handling** — prevents the program from crashing on wrong input.

## Project Structure

```python
class Student
├── __init__()
├── add_mark()
├── calculate_total()
├── calculate_percentage()
├── calculate_grade()
└── display_report_card()
```

## What makes this project better?

What makes this project more complete is that it does not only work for ideal input. It also handles real-world mistakes.

If someone enters letters instead of marks, leaves fields empty, or types marks outside the valid range, the program responds safely and asks for correct input again.

That makes the project more practical, user-friendly, and closer to how actual systems are built.

