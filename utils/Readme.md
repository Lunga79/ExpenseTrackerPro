# Utils

The `utils` module contains utility functions used by ExpenseTrackerPro to present expense analytics and export expense records into an Excel spreadsheet.

## Chart Utility (`chart.py`)

The chart utility provides a visual representation of a user's expenses using Matplotlib.

The `show_chart(expense_data, total_spent, budget)` function:

- Accepts expense data grouped by category.
- Extracts category names and their corresponding expense amounts.
- Displays expenses in a bar chart.
- Adds a dashed horizontal line to indicate the budget limit.
- Labels the chart with its title, category axis, amount axis, and legend.
- Displays the chart using Matplotlib.

If no expense data is available, the function returns without displaying a chart.

## Excel Export Utility (`export.py`)

The export utility allows users to export their recorded expenses into an Excel spreadsheet.

The `export_excel(user_id)` function:

- Retrieves expense categories, amounts, and dates for the specified user from the database.
- Checks whether expense records are available.
- Creates a Pandas DataFrame containing the retrieved records.
- Exports the data into an Excel file named `expenses_export.xlsx`.
- Saves the spreadsheet in the current user's Documents folder.
- Returns the saved file path.

If no expense records are found, the function returns the message `No expenses found`.

## Dependencies

- Matplotlib – for displaying expense charts.
- Pandas – for organizing expense records and exporting spreadsheet data.
- SQLite – for retrieving expense records from the application database.

## Purpose

The utilities support the application's reporting functions by providing graphical expense presentation and Excel-based expense data export.
