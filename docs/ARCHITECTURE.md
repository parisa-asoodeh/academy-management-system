# Architecture

The project follows a classic Three-Layer Architecture.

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
SQLite Database (SQLAlchemy ORM)
```

### Layers

- **PL**: Tkinter forms and user interaction.
- **BLL**: Business rules and validations.
- **DAL**: Database operations through the Repository pattern.
- **BE**: SQLAlchemy entity models.