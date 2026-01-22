# Expense Tracker with Lambda Functions

## Technical Specification

Lambda functions give you a concise way to write small, throwaway functions in your code.

In this project, you'll explore the power of Lambda Functions by creating an expense tracker. Your resulting app will demonstrate how you can use Lambda Functions for efficient, streamlined operations.

## Task Description

The task is to create an interactive expense tracker application that allows users to manage their expenses. The application demonstrates the practical use of lambda functions for data processing operations such as mapping and filtering.

### Requirements:
- Implement an expense tracking system with a menu-driven interface
- Allow users to add expenses with amount and category
- Display all expenses in a formatted manner
- Calculate the total of all expenses using lambda functions
- Filter expenses by category using lambda functions
- Provide an interactive menu with options to:
  1. Add an expense
  2. List all expenses
  3. Show total expenses
  4. Filter expenses by category
  5. Exit the program

### Example Usage:
- Add expense: Amount `50.00`, Category `Food`
- Add expense: Amount `30.00`, Category `Transport`
- Add expense: Amount `25.00`, Category `Food`
- Total expenses: `105.00`
- Filter by `Food`: Shows expenses totaling `75.00`

## Implementation Description

The implementation consists of several functions that work together to create a functional expense tracker:

### 1. **add_expense(expenses, amount, category)**
   This function adds a new expense to the expenses list:
   - Takes three parameters: the expenses list, amount (float), and category (string)
   - Creates a dictionary with `'amount'` and `'category'` keys
   - Appends the expense dictionary to the expenses list
   - Uses a simple dictionary structure to store expense data

### 2. **print_expenses(expenses)**
   This function displays all expenses in a readable format:
   - Iterates through the expenses list using a `for` loop
   - Prints each expense with formatted output showing amount and category
   - Uses f-string formatting for clean output: `Amount: X, Category: Y`

### 3. **total_expenses(expenses)**
   This function calculates the total of all expenses using lambda functions:
   - Uses `map()` with a lambda function to extract the `'amount'` from each expense dictionary
   - Lambda function: `lambda expense: expense['amount']`
   - Applies `sum()` to the mapped values to get the total
   - Demonstrates the power of lambda functions for concise data extraction
   - Returns the total sum as a float

### 4. **filter_expenses_by_category(expenses, category)**
   This function filters expenses by a specific category using lambda functions:
   - Uses `filter()` with a lambda function to match expenses by category
   - Lambda function: `lambda expense: expense['category'] == category`
   - Returns a filter object containing only expenses matching the specified category
   - Demonstrates lambda functions for conditional filtering operations

### 5. **main()**
   This function provides the interactive menu-driven interface:

   **Initialization**:
   - Creates an empty `expenses` list to store all expense records

   **Menu Loop**:
   - Uses a `while True` loop to keep the program running until the user chooses to exit
   - Displays a menu with 5 options:
     1. Add an expense
     2. List all expenses
     3. Show total expenses
     4. Filter expenses by category
     5. Exit

   **Menu Options**:
   - **Option 1**: Prompts for amount and category, then calls `add_expense()`
   - **Option 2**: Calls `print_expenses()` to display all expenses
   - **Option 3**: Calls `total_expenses()` and displays the result
   - **Option 4**: Prompts for a category, filters expenses, and displays filtered results
   - **Option 5**: Breaks the loop to exit the program

### 3. **Lambda Functions Usage**

   The implementation demonstrates two key uses of lambda functions:

   **1. Mapping with Lambda** (in `total_expenses`):
   ```python
   sum(map(lambda expense: expense['amount'], expenses))
   ```
   - Extracts the amount from each expense dictionary
   - More concise than defining a separate function
   - Perfect for simple, one-time operations

   **2. Filtering with Lambda** (in `filter_expenses_by_category`):
   ```python
   filter(lambda expense: expense['category'] == category, expenses)
   ```
   - Filters expenses based on category matching
   - Provides a clean, inline way to express the filtering condition
   - Returns an iterator that can be used directly

### 4. **Key Features**

   - **Lambda Functions**: Demonstrates practical use of lambda functions with `map()` and `filter()`
   - **Data Structures**: Uses lists and dictionaries to store expense data
   - **Interactive Interface**: Menu-driven program with user input handling
   - **Functional Programming**: Combines lambda functions with built-in functions like `map()`, `filter()`, and `sum()`
   - **Modular Design**: Separates concerns into individual functions
   - **User-Friendly Output**: Formatted display of expenses and totals

### 5. **Usage Example**

   ```python
   # The program runs interactively:
   # 
   # Expense Tracker
   # 1. Add an expense
   # 2. List all expenses
   # 3. Show total expenses
   # 4. Filter expenses by category
   # 5. Exit
   # Enter your choice: 1
   # Enter amount: 50.00
   # Enter category: Food
   # 
   # [Menu appears again...]
   # Enter your choice: 3
   # Total Expenses: 50.0
   ```

### 6. **Data Flow**

   1. User adds expenses through the menu (Option 1)
   2. Expenses are stored as dictionaries in a list
   3. User can view all expenses (Option 2)
   4. User can calculate total using lambda + map (Option 3)
   5. User can filter by category using lambda + filter (Option 4)

This implementation demonstrates the use of:
- **Variables**: Storing expense data in lists and dictionaries
- **Functions**: Modular functions for different operations
- **Loops**: `while` loop for menu iteration, `for` loop for displaying expenses
- **Conditional Statements**: `if-elif` statements for menu choice handling
- **Lambda Functions**: Concise anonymous functions for mapping and filtering
- **Built-in Functions**: `map()`, `filter()`, `sum()` combined with lambdas
- **Data Structures**: Lists and dictionaries for organizing expense data
- **User Input/Output**: Interactive program with `input()` and `print()`
- **Functional Programming Concepts**: Using lambda functions with higher-order functions
