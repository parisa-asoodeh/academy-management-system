# Academy Management System

![Python](https://img.shields.io/badge/Python-3.14%2B-blue?logo=python)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green)
![SQLAlchemy](https://img.shields.io/badge/ORM-SQLAlchemy-red)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57)


![Architecture](https://img.shields.io/badge/Architecture-Three%20Layer-success)
![Pattern](https://img.shields.io/badge/Pattern-Repository-blueviolet)

![Version](https://img.shields.io/badge/Version-v1.0-orange)
![Status](https://img.shields.io/badge/Status-Active%20Development-success)


A desktop application for managing a programming academy, developed with Python, Tkinter, SQLAlchemy, and SQLite using a classic Three-Layer Architecture.

The project demonstrates desktop application development using Object-Oriented Programming, Repository Pattern, SQLAlchemy ORM, and separation of concerns.

---

## Table of Contents

- [Project Preview](#project-preview)
- [Features](#features)
- [Technical Highlights](#technical-highlights)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Technologies Used](#technologies-used)
- [Installation](#installation)
- [How to Run](#how-to-run)
- [Business Rules](#business-rules)
- [Documentation](#documentation)
- [Roadmap](#roadmap)
- [License](#license)
- [Author](#author)

---

## Project Preview

<table align="center">
  <tr>
    <td align="center">
      <img src="docs/screenshots/students.png" width="420"><br>
      <b>Students</b>
    </td>
    <td width="30"></td>
    <td align="center">
      <img src="docs/screenshots/teachers.png" width="420"><br>
      <b>Teachers</b>
    </td>
  </tr>

  <tr><td height="25"></td></tr>

  <tr>
    <td align="center">
      <img src="docs/screenshots/languages.png" width="420"><br>
      <b>Languages</b>
    </td>
    <td width="30"></td>
    <td align="center">
      <img src="docs/screenshots/registration.png" width="420"><br>
      <b>Registration</b>
    </td>
  </tr>

  <tr><td height="25"></td></tr>

  <tr>
    <td colspan="3" align="center">
      <img src="docs/screenshots/search.png" width="520"><br>
      <b>Search</b>
    </td>
  </tr>
</table>

---

## Features

- Student management (Create, Read, Update, Delete)
- Teacher management
- Programming language management
- Course registration
- Student reporting and search
- SQLite database integration
- Business validation layer
- Repository Pattern implementation
- Three-Layer Architecture

---

## Technical Highlights

- Three-Layer Architecture (PL / BLL / DAL / BE)
- Repository Pattern
- SQLAlchemy ORM relationships
- Many-to-Many association table with additional data
- Separation of UI and Business Logic
- Business validation before database operations
- Duplicate registration prevention
- Data integrity protection
- Foreign key relationship handling
- Tkinter desktop interface

---

## Architecture

The application is organized using a classic layered architecture.

```
Presentation Layer (PL)
        │
        ▼
Business Logic Layer (BLL)
        │
        ▼
Data Access Layer (DAL)
        │
        ▼
SQLAlchemy ORM
        │
        ▼
SQLite Database
```

### Layer Responsibilities

### Presentation Layer (PL)

Responsible for:

- User Interface
- Forms
- Input collection
- Displaying results

### Business Logic Layer (BLL)

Responsible for:

- Business rules
- Data validation
- Application logic

### Data Access Layer (DAL)

Responsible for:

- CRUD operations
- Repository Pattern
- Database communication

### Business Entities (BE)

Responsible for:

- SQLAlchemy models
- Relationships
- Entity definitions

---

## Project Structure

```text
academy-management-system/
│
├── BE/                 # Entity models
├── BLL/                # Business logic
├── DAL/                # Data access layer
├── PL/                 # Tkinter presentation layer
├── docs/
│   ├── screenshots/
│   ├── ARCHITECTURE.md
│   ├── CHANGELOG.md
│   ├── REFACTOR_PLAN.md
│   └── ROADMAP.md
├── .gitignore
├── LICENSE
├── database.py
├── main.py
├── README.md
└── requirements.txt
```

---

## Technologies Used

- Python 3
- Tkinter
- SQLAlchemy
- SQLite
- Object-Oriented Programming (OOP)
- Repository Pattern

---

## Installation

### Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/academy-management-system.git
```

### Move into the project directory:

```bash
cd academy-management-system
```

### Create a virtual environment:

```bash
python -m venv .venv
```

### Activate the virtual environment.

#### Windows

```bash
.venv\Scripts\activate
```

#### Linux / macOS

```bash
source .venv/bin/activate
```

### Install the required packages:

```bash
pip install -r requirements.txt
```

---

## How to Run

### Run the application:

```bash
python main.py
```

---

## Business Rules

The application validates several business rules before interacting with the database.

### Student

- National ID must contain exactly **10 digits**.
- National ID must be unique.
- Phone number must contain **11 digits**.
- Phone number must start with **0**.
- Minimum student age is **9 years**.

### Teachers

- Duplicate teacher names are not allowed.

### Programming Languages

- Duplicate programming languages are not allowed.

### Registration

- A student cannot register for the same course twice.

### Data Integrity

To preserve database consistency:

- Parent records cannot be deleted while referenced by registrations.
- Foreign key relationships are validated before deletion.
- Invalid delete operations are prevented at the business layer.

---

## Documentation

Additional project documentation is available in the docs/ directory.

---

## Roadmap

Planned future improvements:

- Advanced search filters
- Export reports to Excel
- Dashboard
- Automated testing
- Dependency Injection
- Generic CRUD services
- UI redesign
- Migration to PySide6
- User authentication

---

## License

This project is licensed under the MIT License.
See the LICENSE file for details.

---

## Author

**Parisa Asoodeh**

This project was developed as part of my journey in learning:

- Object-Oriented Programming
- Layered Architecture
- SQLAlchemy ORM
- Repository Pattern
- Desktop Application Development with Python

Although this repository contains only a few commits, the project was originally developed before I started using Git for version control.

Interested in software architecture, backend development, and building maintainable applications.