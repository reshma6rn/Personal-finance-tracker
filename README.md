# Personal Finance Tracker 💰

A simple Python application that helps users keep track of their income, expenses, and savings throughout the year.

I built this project to practise Python programming by creating something practical rather than just writing small individual programs. The idea was to develop a personal finance management system where users can record their daily transactions, review their spending habits, and understand how much they save over time.

## What does this project do?

The application provides a menu-driven interface where users can register, log in, and manage their financial records.

Users can add their income and expenses, organise transactions by category, and view financial summaries for different months and years.

## Key Features

**1. User Registration and Login**
- Create an account and log in.
- Store passwords using secure password hashing.
- Maintain separate transaction records for each user.

**2. Income and Expense Tracking**
- Record income from different sources.
- Add expenses under categories such as food, shopping, transportation, and other personal expenses.
- View previously recorded transactions.
- Edit or delete transactions when needed.

**3. Monthly and Annual Reports**
- Calculate total monthly income and expenses.
- View monthly savings.
- Generate annual financial summaries.
- Calculate accumulated savings across the selected months.

**4. Spending and Savings Analysis**
- Analyse expenses category by category.
- Identify the highest spending category.
- Calculate monthly savings percentage.

**5. Data Storage and Validation**
- Store user and transaction information in JSON files.
- Validate user inputs to avoid invalid transaction entries.
- Handle common input and file-related errors.
- Create a backup of transaction data before saving changes.

## Technologies and Python Concepts

I developed this project using Python and its built-in libraries.

- Python
- JSON for data storage
- File handling
- Functions and modular programming
- Exception handling
- Input validation
- Password hashing using `hashlib`
- Date and time handling using `datetime`
- Unique transaction IDs using `uuid`

No external Python packages are required.

## Project Structure

```text
Personal-Finance-Tracker/
│
├── main.py
├── auth.py
├── finance.py
├── reports.py
├── storage.py
├── .gitignore
└── README.md
```

## Running the Project

To run this application locally:

1. Clone this repository.
2. Open the project folder in PyCharm or your preferred Python IDE.
3. Make sure Python 3 is installed.
4. Run `main.py`.
5. Register a new account and log in to start using the application.

The application creates its JSON data files locally when needed.

## What I Learned

Building this project helped me understand how different Python concepts work together in a practical application.

I gained hands-on experience with:
- Breaking a larger program into multiple Python modules.
- Working with files and storing data in JSON format.
- Implementing registration and login functionality.
- Handling user inputs and unexpected errors.
- Performing financial calculations using Python.
- Debugging and testing different application features.

One of the most useful parts of this project was connecting transaction management with monthly and annual financial analysis.

## Future Improvements

There are several features I would like to explore in future versions:
- Interactive dashboards and spending visualisations.
- Exporting reports to CSV or Excel.
- SQLite database integration.
- A graphical or web-based interface.
- More advanced spending insights.

## A Note About This Project

This project was developed for learning and portfolio demonstration purposes. It uses local JSON files to store user and transaction data. These files are not encrypted, so the application is intended for use with sample data rather than sensitive personal financial information.


---

**Built with Python | Personal Portfolio Project**
