# ExpenseTrackerPro

### Personal Finance Management and Spending Analysis System

ExpenseTrackerPro is a Python-based desktop application developed to support personal financial management through expense tracking, budget monitoring, expenditure analysis, and predictive spending insights. Built with Kivy, the application provides an integrated environment in which users can record financial transactions, monitor their spending behaviour, and evaluate their expenditure against predefined budgets.

The system combines relational data storage, data processing, statistical analysis, and machine learning to provide users with a practical approach to managing personal finances. Its modular implementation separates application functionality into dedicated services, supporting maintainability and further development.

## Core Capabilities

### 1. User Account Management
The application provides individual user registration and authentication. During registration, users supply their account credentials, preferred currency, and initial spending budget. Financial records are associated with individual user accounts.

### 2. Expense Recording and Management
The expense management functionality enables users to maintain their financial transaction records. Users can:
- Record expenses using categories, monetary amounts, and transaction dates.
- Retrieve and review previously recorded expenses.
- Modify existing expense records.
- Delete expense records when necessary.

### 3. Budget Monitoring and Financial Dashboard
The dashboard provides an overview of the user's financial position by presenting the allocated budget, cumulative expenditure, and remaining balance. Budget monitoring logic evaluates expenditure against the available budget and generates alerts when spending exceeds or approaches the predefined limit.

Users can also update their allocated budgets through the dashboard.

### 4. Expenditure Analytics and Visualisation
The analytics component processes recorded expense data to determine expenditure distribution across different categories. Using Pandas, the application groups financial records by category and calculates the corresponding expenditure totals.

These results are passed to the charting component for graphical representation, allowing users to examine their spending distribution and identify major expenditure categories.

### 5. Machine Learning-Based Spending Prediction
ExpenseTrackerPro incorporates a predictive analytics component implemented using Scikit-learn.

The prediction model applies Linear Regression to historical expense amounts. NumPy is used to generate sequential numerical observations representing the order of recorded transactions, while Pandas facilitates data preparation.

The model generates a spending estimate and evaluates the result against the user's allocated budget. Based on this comparison, the application provides spending alerts indicating potential budget pressure or expenditure levels that remain within the defined limit.

### 6. Financial Data Export
The application includes an Excel export capability that enables users to extract their recorded expense information into spreadsheet format. This supports external financial record-keeping, review, and further analysis.

## Technology Stack

| Technology | Implementation |
|---|---|
| Python | Core application logic and functionality |
| Kivy | Desktop graphical user interface |
| SQLite | Local relational database |
| Pandas | Data manipulation and expenditure analysis |
| NumPy | Numerical operations and prediction input preparation |
| Scikit-learn | Linear Regression model |
| Matplotlib | Financial chart visualisation |
| OpenPyXL | Excel spreadsheet processing |
| PyInstaller | Windows executable packaging |

## Database Management

The application uses SQLite for persistent local data storage. Database initialisation is performed automatically when the application starts.

The database contains two primary relational tables:

**Users:** Maintains user account information, including usernames, passwords, preferred currencies, and allocated budgets.

**Expenses:** Maintains individual financial transactions, including expense identifiers, associated user identifiers, categories, monetary amounts, and transaction dates.

The application stores its database in a dedicated directory within the Windows AppData location. This approach keeps application data separate from the application installation files.

## Application Execution

### Development Environment

The application requires Python 3.x and the following dependencies:

- Kivy
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- OpenPyXL

Install the dependencies using:

```bash
pip install kivy pandas numpy scikit-learn matplotlib openpyxl
```

### Running from Source

Clone the repository:

```bash
git clone https://github.com/USERNAME/ExpenseTrackerPro.git
```

Navigate to the application directory:

```bash
cd ExpenseTrackerPro
```

Launch the application:

```bash
python main.py
```

The SQLite database is initialised automatically during application startup.

### Windows Deployment

ExpenseTrackerPro includes a Windows installation package generated through the PyInstaller packaging process. The installer provides an alternative to launching the application directly from its Python source files.

## Technical Design Considerations

The application adopts a modular development approach, separating graphical presentation, database operations, authentication, expense processing, analytics, and predictive functionality.

This separation promotes code organisation and allows individual application components to be maintained and extended independently.

Financial records are stored locally, and expense retrieval and analysis are performed using user-specific database queries.

## Development Roadmap

Potential areas for continued development include:

- Enhanced financial analytics and reporting.
- Improved predictive modelling using more comprehensive historical data.
- Stronger authentication and data protection mechanisms.
- Expanded budget management and financial monitoring capabilities.
- Improved validation and error handling.
- Further refinements to the desktop user interface.

## License

No formal open-source licence has currently been specified.

---

**ExpenseTrackerPro**  
*Desktop-Based Personal Finance Management, Budget Monitoring, and Predictive Spending Analysis.*
