# Personal Finance Tracker

A personal finance tracking application built with Python, Streamlit, Pandas and SQLite. The application allows users to manage financial transactions, monitor their balance and visualize spending habits.

## Features

- Add, edit and delete income and expense transactions.
- Track total income, expenses and financial balance.
- Visualize expenses by category.
- Compare income and expenses.
- Filter transactions by type, category and description.
- Export transactions to CSV.
- Store data persistently using SQLite.
- Automated database testing with pytest and GitHub Actions.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | User interface |
| Pandas | Data processing and analysis |
| SQLite | Persistent data storage |
| pytest | Automated testing |
| GitHub Actions | Continuous Integration |

## Getting Started

Clone the repository:

```bash
git clone https://github.com/SashaHiltunen/financial-tracking.git
cd financial-tracking
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app.py
```

## Project Structure

```text
financial-tracking/
├── .github/
│   └── workflows/
│       └── tests.yml
├── app.py
├── database.py
├── test_database.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Testing

Run the automated database tests:

```bash
python -m pytest -v
```

The tests cover database initialization, transaction creation, retrieval, updates and deletion. Each test uses an isolated temporary database.

GitHub Actions is configured to run the tests automatically on pushes and pull requests.

## Project Goals

This personal project was developed to gain practical experience in software development, database management, data visualization, automated testing and Continuous Integration.
