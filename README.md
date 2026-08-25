# student-management-system-oop
A Python Student Management System
# Student Management System

A Python-based intermediate project designed to demonstrate the four core pillars of Object-Oriented Programming (OOP) using an interactive console interface.

## 🚀 OOP Concepts Applied

*   **Abstraction**: Implements an abstract base class `Person` to enforce a blueprint for all university entities.
*   **Encapsulation**: Secures student grades via private attributes (`__grades`) and restricts access using secure validation methods.
*   **Multi-level Inheritance**: Features a two-tiered hierarchy where `Student` inherits from `Person`, and specialized classes (`NationalStudent` and `InternationalStudent`) inherit from `Student`.
*   **Polymorphism**: Overrides core methods like `calculate_fees()` and `get_details()` to evaluate specific rules dynamically based on the student type at runtime.

## 🛠️ How to Run

1. Ensure you have **Python 3.x** installed.
2. Run the script using your terminal:
   ```bash
   python student_system.py
   ```
