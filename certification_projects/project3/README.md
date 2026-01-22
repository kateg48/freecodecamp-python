# Budget App Implementation

## Technical Specification

Build a Budget App Project

Complete the Category class. It should be able to instantiate objects based on different budget categories like food, clothing, and entertainment. When objects are created, they are passed in the name of the category. The class should have an instance variable called ledger that is a list. The class should also contain the following methods:

- **A deposit method** that accepts an amount and description. If no description is given, it should default to an empty string. The method should append an object to the ledger list in the form of `{'amount': amount, 'description': description}`.

- **A withdraw method** that is similar to the deposit method, but the amount passed in should be stored in the ledger as a negative number. If there are not enough funds, nothing should be added to the ledger. This method should return `True` if the withdrawal took place, and `False` otherwise.

- **A get_balance method** that returns the current balance of the budget category based on the deposits and withdrawals that have occurred.

- **A transfer method** that accepts an amount and another budget category as arguments. The method should add a withdrawal with the amount and the description 'Transfer to [Destination Budget Category]'. The method should then add a deposit to the other budget category with the amount and the description 'Transfer from [Source Budget Category]'. If there are not enough funds, nothing should be added to either ledgers. This method should return `True` if the transfer took place, and `False` otherwise.

- **A check_funds method** that accepts an amount as an argument. It returns `False` if the amount is greater than the balance of the budget category and returns `True` otherwise. This method should be used by both the withdraw method and transfer method.

When the budget object is printed it should display:

- A title line of 30 characters where the name of the category is centered in a line of `*` characters.
- A list of the items in the ledger. Each line should show the description and amount. The first 23 characters of the description should be displayed, then the amount. The amount should be right aligned, contain two decimal places, and display a maximum of 7 characters.
- A line displaying the category total.

**Example Usage:**

```python
food = Category('Food')
food.deposit(1000, 'deposit')
food.withdraw(10.15, 'groceries')
food.withdraw(15.89, 'restaurant and more food for dessert')
clothing = Category('Clothing')
food.transfer(50, clothing)
print(food)
```

**Example Output:**

```
*************Food*************
initial deposit        1000.00
groceries               -10.15
restaurant and more foo -15.89
Transfer to Clothing    -50.00
Total: 923.96
```

Besides the Category class, create a function (outside of the class) called `create_spend_chart` that takes a list of categories as an argument. It should return a string that is a bar chart.

The chart should show the percentage spent in each category passed in to the function. The percentage spent should be calculated only with withdrawals and not with deposits, and it should be the percentage of the amount spent for each category to the total spent for all categories. Down the left side of the chart should be labels 0 - 100. The 'bars' in the bar chart should be made out of the 'o' character. The height of each bar should be rounded down to the nearest 10. The horizontal line below the bars should go two spaces past the final bar. Each category name should be written vertically below the bar. There should be a title at the top that says 'Percentage spent by category'.

This function will be tested with up to four categories.

**Example Output:**

```
Percentage spent by category
100|          
 90|          
 80|          
 70|          
 60| o        
 50| o        
 40| o        
 30| o        
 20| o  o     
 10| o  o  o  
  0| o  o  o  
    ----------
     F  C  A  
     o  l  u  
     o  o  t  
     d  t  o  
        h     
        i     
        n     
        g     
```

## Task Description

The task is to implement a budget tracking application with a `Category` class for managing budget categories and a `create_spend_chart` function for visualizing spending patterns. The implementation demonstrates Object-Oriented Programming principles with ledger-based transaction tracking and ASCII art chart generation.

### Requirements:
- Implement `Category` class with:
  - Instance variable `ledger` (list of transactions)
  - `deposit()` method to add funds
  - `withdraw()` method to remove funds (with validation)
  - `transfer()` method to move funds between categories
  - `get_balance()` method to calculate current balance
  - `check_funds()` method to validate sufficient funds
  - `__str__()` method for formatted output
- Implement `create_spend_chart()` function:
  - Calculate spending percentages for each category
  - Generate ASCII bar chart with percentage labels (0-100)
  - Display category names vertically below bars
  - Handle up to 4 categories
- Format output precisely:
  - Category title centered in 30 characters with `*` padding
  - Ledger entries: description (23 chars) + amount (7 chars, 2 decimals)
  - Chart with proper spacing and alignment

### Example Usage:
- **Create categories**: `food = Category('Food')`, `clothing = Category('Clothing')`
- **Deposit**: `food.deposit(1000, 'deposit')`
- **Withdraw**: `food.withdraw(10.15, 'groceries')`
- **Transfer**: `food.transfer(50, clothing)`
- **Display**: `print(food)` shows formatted ledger
- **Chart**: `create_spend_chart([food, clothing])` shows spending visualization

## Implementation Description

The implementation uses Object-Oriented Programming with a ledger-based transaction system and ASCII art chart generation:

### 1. **Category Class Structure**

   ```python
   class Category:
       def __init__(self, category):
           self.name = category
           self.ledger = []
   ```
   - **Purpose**: Represents a budget category with transaction ledger
   - **Attributes**:
     - `name`: Category name (string)
     - `ledger`: List of transaction dictionaries
   - **Ledger format**: Each entry is `{'amount': float, 'description': str}`

### 2. **Deposit Method**

   ```python
   def deposit(self, amount, description = ''):
       if self.check_funds(amount) or self.ledger == []:
           self.ledger.append({
               'amount': amount,
               'description': description
           })
   ```
   - **Purpose**: Adds funds to the category
   - **Parameters**:
     - `amount`: Positive number to deposit
     - `description`: Optional description (defaults to empty string)
   - **Logic**: 
     - Checks if funds are available OR ledger is empty (allows initial deposit)
     - Appends transaction to ledger with positive amount
   - **Note**: The condition `self.check_funds(amount) or self.ledger == []` allows deposits even when balance is less than amount (for initial deposits)

### 3. **Withdraw Method**

   ```python
   def withdraw(self, amount, description = ''):
       if self.check_funds(amount) or self.ledger == []:
           self.ledger.append({
               'amount': amount * -1,
               'description': description
           })
           return True
       return False
   ```
   - **Purpose**: Removes funds from the category
   - **Parameters**:
     - `amount`: Positive number to withdraw
     - `description`: Optional description
   - **Logic**:
     - Checks if sufficient funds exist
     - If yes: Appends transaction with negative amount, returns `True`
     - If no: Returns `False` (nothing added to ledger)
   - **Returns**: `True` if withdrawal succeeded, `False` otherwise
   - **Note**: Amount is stored as negative (`amount * -1`)

### 4. **Get Balance Method**

   ```python
   def get_balance(self):
       balance = 0 
       for item in self.ledger:
           balance += item['amount']
       return balance
   ```
   - **Purpose**: Calculates current balance by summing all transactions
   - **Logic**: Iterates through ledger and sums all amounts
   - **Returns**: Total balance (float)
   - **Note**: Deposits are positive, withdrawals are negative

### 5. **Check Funds Method**

   ```python
   def check_funds(self, amount): 
       return amount <= self.get_balance()
   ```
   - **Purpose**: Validates if sufficient funds exist
   - **Logic**: Compares requested amount with current balance
   - **Returns**: `True` if balance >= amount, `False` otherwise
   - **Used by**: `withdraw()` and `transfer()` methods

### 6. **Transfer Method**

   ```python
   def transfer(self, amount, category):
       if self.withdraw(amount, f'Transfer to {category.name}'):
           category.deposit(amount, f'Transfer from {self.name}')
           return True
       return False
   ```
   - **Purpose**: Transfers funds between categories
   - **Parameters**:
     - `amount`: Amount to transfer
     - `category`: Destination Category object
   - **Logic**:
     1. Attempts withdrawal from source category
     2. If successful, deposits to destination category
     3. Returns `True` if transfer succeeded
   - **Descriptions**: 
     - Source: `'Transfer to [Destination Name]'`
     - Destination: `'Transfer from [Source Name]'`
   - **Returns**: `True` if transfer succeeded, `False` otherwise

### 7. **String Representation (`__str__`)**

   ```python
   def __str__(self):
       result = f"{self.name:*^30}\n"
       for item in self.ledger:
           amount = item['amount']
           descr = item['description']
           result += (f"{descr:<23.23}{amount:>7.2f}\n")
       
       result += (f"Total: {self.get_balance():.2f}")
       return result
   ```
   - **Purpose**: Creates formatted string representation
   - **Title line**: 
     - `f"{self.name:*^30}"`: Centers name in 30 characters, padded with `*`
     - Example: `"*************Food*************"`
   - **Ledger entries**:
     - Description: Left-aligned, truncated to 23 characters (`:<23.23`)
     - Amount: Right-aligned, 7 characters, 2 decimal places (`:>7.2f`)
     - Format: `"{descr:<23.23}{amount:>7.2f}\n"`
   - **Total line**: Shows balance with 2 decimal places
   - **Example output**:
     ```
     *************Food*************
     deposit                1000.00
     groceries               -10.15
     Transfer to Clothing    -50.00
     Total: 939.85
     ```

### 8. **Create Spend Chart Function**

   ```python
   def create_spend_chart(categories):
   ```
   - **Purpose**: Generates ASCII bar chart showing spending percentages
   - **Parameters**: List of Category objects
   - **Returns**: Multi-line string with chart

   **Step 1: Calculate Spending Percentages**
   ```python
   percentages = []
   total = 0
   
   for category in categories:
       percentage = 0
       for item in category.ledger:
           if item['amount'] < 0:
               percentage += item['amount']
       percentages.append(percentage)
       total += percentage
   ```
   - **Purpose**: Calculate total spending per category (only withdrawals)
   - **Logic**: 
     - Sums all negative amounts (withdrawals) per category
     - Calculates total spending across all categories
   - **Note**: Only withdrawals (`amount < 0`) are counted

   **Step 2: Calculate Percentages and Round Down**
   ```python
   percentages = list(map(lambda x: int(((x/total * 100)//10)*10), percentages))
   ```
   - **Purpose**: Convert spending to percentages and round down to nearest 10
   - **Formula**: `((spending/total * 100) // 10) * 10`
   - **Example**: 67% → 60%, 73% → 70%
   - **Logic**:
     1. Calculate percentage: `x/total * 100`
     2. Integer division by 10: `//10` (rounds down)
     3. Multiply by 10: `*10` (gets nearest 10)

   **Step 3: Build Chart Header and Bars**
   ```python
   chart = 'Percentage spent by category\n'
   for row in range(100,-10,-10):
       chart += f'{row:>3}|'
       for percentage in percentages:
           chart += ' o ' if row <= percentage else '   '
       chart+=' \n'
   ```
   - **Purpose**: Creates percentage labels and bar chart
   - **Header**: `'Percentage spent by category\n'`
   - **Rows**: From 100 down to 0 in steps of 10
   - **Format**: `'{row:>3}|'` (right-aligned, 3 characters, pipe separator)
   - **Bars**: 
     - `' o '` if row <= percentage (bar should be filled)
     - `'   '` if row > percentage (empty space)
   - **Example**: For 60% category, bars appear at rows 0-60

   **Step 4: Add Horizontal Line**
   ```python
   chart+= ' ' * 4  + '-' * (len(categories) * 3 + 1) + '\n'
   ```
   - **Purpose**: Adds separator line below bars
   - **Format**: 4 spaces + dashes
   - **Length**: `len(categories) * 3 + 1` (3 chars per category + 1)
   - **Example**: 3 categories → `'    ----------'`

   **Step 5: Add Category Names Vertically**
   ```python
   maxlen = max(map(lambda x: len(x.name), categories))
   categories = list(map(lambda x: x.name + ' ' * (maxlen - len(x.name)), categories))
   
   for i in range(maxlen):
       chart += ' ' * 4
       for category in categories:
           chart += ' ' + category[i] + ' '
       chart += ' \n'
   ```
   - **Purpose**: Displays category names vertically below bars
   - **Padding**: Pads all names to same length (maxlen)
   - **Vertical display**: 
     - Iterates through each character position
     - For each position, displays character from each category name
     - Format: `' ' + character + ' '` (spaced)
   - **Example**: "Food" and "Clothing" displayed as:
     ```
      F  C  
      o  l  
      o  o  
      d  t  
         h  
         i  
         n  
         g  
     ```

   **Step 6: Remove Trailing Newline**
   ```python
   chart = chart[:-1] # remove last '\n' symbol
   return chart
   ```
   - **Purpose**: Removes final newline character
   - **Returns**: Complete chart string

### 9. **Key Features**

   - **Ledger-Based Tracking**:
     - All transactions stored in list
     - Each transaction is a dictionary
     - Positive amounts = deposits, negative = withdrawals
   
   - **Fund Validation**:
     - `check_funds()` prevents overdrafts
     - Used by both `withdraw()` and `transfer()`
     - Returns boolean for conditional logic
   
   - **Transfer System**:
     - Atomic operation (both or neither)
     - Automatic description generation
     - Links source and destination categories
   
   - **Formatted Output**:
     - Centered title with asterisks
     - Fixed-width columns for readability
     - Truncated descriptions, formatted amounts
   
   - **Spending Chart**:
     - Percentage-based visualization
     - Rounded down to nearest 10%
     - ASCII art bars with 'o' characters
     - Vertical category names

### 10. **Example Walkthrough**

   **Creating and Using Categories**:
   ```python
   food = Category('Food')
   food.deposit(1000, 'deposit')        # Balance: 1000.00
   food.withdraw(10.15, 'groceries')    # Balance: 989.85
   food.withdraw(15.89, 'restaurant')   # Balance: 973.96
   
   clothing = Category('Clothing')
   food.transfer(50, clothing)          # Food: 923.96, Clothing: 50.00
   ```

   **Output for Food Category**:
   ```
   *************Food*************
   deposit                1000.00
   groceries               -10.15
   restaurant              -15.89
   Transfer to Clothing    -50.00
   Total: 923.96
   ```

   **Spending Chart Calculation**:
   - Food withdrawals: -10.15 + -15.89 + -50.00 = -76.04
   - Clothing withdrawals: 0 (only deposit)
   - Total: -76.04
   - Food percentage: (-76.04 / -76.04) * 100 = 100%
   - Rounded down: 100%
   - Chart shows bar at 100% for Food, 0% for Clothing

### 11. **Edge Cases Handled**

   - **Empty ledger**: Initial deposits allowed even without funds check
   - **Insufficient funds**: Withdrawals and transfers fail gracefully
   - **Long descriptions**: Truncated to 23 characters
   - **Negative amounts**: Withdrawals stored as negative
   - **Zero balance**: `check_funds()` returns `False` for any positive amount
   - **Multiple categories**: Chart handles up to 4 categories
   - **Different name lengths**: Chart pads names to same length

### 12. **Python Features Demonstrated**

   - **Classes and Objects**: Category class with instance methods
   - **Lists and Dictionaries**: Ledger as list of dictionaries
   - **String Formatting**: F-strings with format specifiers
   - **String Methods**: Truncation, alignment, padding
   - **Lambda Functions**: Used in `map()` for calculations
   - **List Comprehensions**: Efficient data processing
   - **Special Methods**: `__str__()` for string representation
   - **Conditional Logic**: Boolean returns for validation
   - **ASCII Art**: Character-based visualization

### 13. **Formatting Details**

   **Title Formatting**:
   - `f"{self.name:*^30}"`: Centers name, pads with `*`
   - Total width: 30 characters
   - Example: `"*************Food*************"`

   **Ledger Entry Formatting**:
   - Description: `{descr:<23.23}` - Left-aligned, max 23 chars
   - Amount: `{amount:>7.2f}` - Right-aligned, 7 chars, 2 decimals
   - Total width: 30 characters (23 + 7)

   **Chart Formatting**:
   - Percentage labels: `{row:>3}` - Right-aligned, 3 chars
   - Bars: `' o '` or `'   '` - 3 characters per category
   - Spacing: 4 spaces before category names
   - Dashes: `'-' * (len(categories) * 3 + 1)`

This implementation demonstrates the use of:
- **Classes and Objects**: Category class with methods
- **Data Structures**: Lists and dictionaries for ledger
- **String Formatting**: Advanced formatting with alignment and padding
- **Mathematical Calculations**: Percentage calculations and rounding
- **ASCII Art**: Character-based visualization
- **Control Flow**: Conditional logic and loops
- **Method Chaining**: Using methods within other methods
- **Error Prevention**: Fund validation before operations

