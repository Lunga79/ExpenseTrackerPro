# Services

The `services` directory contains the core application logic for ExpenseTrackerPro. It separates user authentication, expense management, financial analytics, and spending prediction from the user interface.

## Service Modules

### 1. `auth_service.py`
Handles user registration and login.

- Registers users with a username, password, currency, and budget.
- Checks login credentials against the users stored in the database.
- Returns the matching user record when authentication is successful.
- Handles registration errors by returning a failure result.

### 2. `expense_service.py`
Handles expense records and spending calculations.

- Adds new expenses to the database.
- Retrieves expenses belonging to a particular user.
- Updates existing expense records.
- Deletes expense records.
- Calculates the total amount spent by a user.

### 3. `analytics_service.py`
Provides expense analysis by category.

- Retrieves expense categories and their corresponding amounts.
- Groups expenses by category.
- Calculates the total amount spent in each category.
- Returns the results as a dictionary for use by the analytics functionality.

### 4. `ai_prediction.py`
Provides spending predictions using Linear Regression.

- Retrieves a user's expense amounts and dates.
- Uses Pandas and NumPy to prepare the expense data.
- Trains a Linear Regression model using the ordered expense records.
- Generates a spending prediction.
- Compares the predicted amount against the user's budget.
- Returns a spending message indicating whether spending is under control, approaching the budget threshold, or predicted to exceed the budget.

The prediction requires at least two expense records. If there is insufficient data, the service returns a message indicating that more expense data is needed.

## Database Integration

The service modules interact with the application's SQLite database through the database connection and cursor defined in `database.py`.

The services use the database to manage user accounts and expense records.

## Technologies Used

- Python
- SQLite
- Pandas
- NumPy
- Scikit-learn

## Purpose

The services layer centralizes the application's main operations and keeps database-related processing, financial calculations, analytics, and spending prediction separate from the Kivy user interface.
