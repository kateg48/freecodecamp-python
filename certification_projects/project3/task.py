"""
Module for budget tracking and category management.

This module provides functionality for managing budget categories,
tracking deposits and withdrawals, transferring funds between categories,
and generating spending charts.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Final


# Constants
TITLE_WIDTH: Final[int] = 30
DESCRIPTION_MAX_LENGTH: Final[int] = 23
AMOUNT_FORMAT_WIDTH: Final[int] = 7
CHART_HEADER: Final[str] = "Percentage spent by category"
CHART_MAX_PERCENTAGE: Final[int] = 100
CHART_STEP: Final[int] = 10
CHART_MARKER: Final[str] = "o"
CHART_SPACING: Final[int] = 3


@dataclass(frozen=True, slots=True)
class LedgerEntry:
    """
    Represents a single entry in a category's ledger.
    
    Attributes:
        amount: Transaction amount (positive for deposits, negative for withdrawals)
        description: Description of the transaction
    """
    amount: float
    description: str
    
    def __post_init__(self) -> None:
        """Validate ledger entry after initialization."""
        if not isinstance(self.amount, (int, float)):
            raise TypeError(f"Amount must be numeric, got {type(self.amount)}")
        if not isinstance(self.description, str):
            raise TypeError(f"Description must be a string, got {type(self.description)}")


class Category:
    """
    Represents a budget category for tracking income and expenses.
    
    This class manages a ledger of transactions (deposits and withdrawals)
    and provides methods to track the balance, transfer funds, and generate
    formatted reports.
    
    Attributes:
        name: Name of the category
        ledger: List of ledger entries (transactions)
    
    Examples:
        >>> food = Category('Food')
        >>> food.deposit(1000, 'initial deposit')
        >>> food.withdraw(10.15, 'groceries')
        >>> print(food.get_balance())
        989.85
    """
    
    def __init__(self, name: str) -> None:
        """
        Initialize a new category.
        
        Args:
            name: Name of the category
        """
        if not name or not name.strip():
            raise ValueError("Category name cannot be empty")
        
        self.name: str = name.strip()
        self.ledger: list[LedgerEntry] = []
    
    def deposit(self, amount: float, description: str = '') -> None:
        """
        Add a deposit (income) to the category.
        
        Args:
            amount: Amount to deposit (must be positive)
            description: Optional description of the deposit
            
        Raises:
            ValueError: If amount is not positive
        """
        if amount <= 0:
            raise ValueError(f"Deposit amount must be positive, got {amount}")
        
        entry = LedgerEntry(amount=float(amount), description=description)
        self.ledger.append(entry)
    
    def withdraw(self, amount: float, description: str = '') -> bool:
        """
        Make a withdrawal (expense) from the category.
        
        The withdrawal will only succeed if there are sufficient funds
        in the category.
        
        Args:
            amount: Amount to withdraw (must be positive)
            description: Optional description of the withdrawal
            
        Returns:
            True if withdrawal was successful, False if insufficient funds
            
        Raises:
            ValueError: If amount is not positive
        """
        if amount <= 0:
            raise ValueError(f"Withdrawal amount must be positive, got {amount}")
        
        if not self.check_funds(amount):
            return False
        
        entry = LedgerEntry(amount=-float(amount), description=description)
        self.ledger.append(entry)
        return True
    
    def transfer(self, amount: float, destination: Category) -> bool:
        """
        Transfer funds from this category to another category.
        
        Args:
            amount: Amount to transfer (must be positive)
            destination: Destination category to receive the funds
            
        Returns:
            True if transfer was successful, False if insufficient funds
            
        Raises:
            ValueError: If amount is not positive
            TypeError: If destination is not a Category instance
        """
        if amount <= 0:
            raise ValueError(f"Transfer amount must be positive, got {amount}")
        if not isinstance(destination, Category):
            raise TypeError(
                f"Destination must be a Category instance, got {type(destination)}"
            )
        
        if self.withdraw(amount, f'Transfer to {destination.name}'):
            destination.deposit(amount, f'Transfer from {self.name}')
            return True
        return False
    
    def get_balance(self) -> float:
        """
        Calculate the current balance of the category.
        
        Returns:
            Current balance (sum of all ledger entries)
        """
        return sum(entry.amount for entry in self.ledger)
    
    def check_funds(self, amount: float) -> bool:
        """
        Check if there are sufficient funds for a transaction.
        
        Args:
            amount: Amount to check (must be positive)
            
        Returns:
            True if balance is sufficient, False otherwise
            
        Raises:
            ValueError: If amount is not positive
        """
        if amount <= 0:
            raise ValueError(f"Amount must be positive, got {amount}")
        
        return amount <= self.get_balance()
    
    def get_total_withdrawals(self) -> float:
        """
        Calculate total amount of withdrawals (expenses).
        
        Returns:
            Total of all negative ledger entries (absolute value)
        """
        return abs(sum(entry.amount for entry in self.ledger if entry.amount < 0))
    
    def __str__(self) -> str:
        """
        Generate a formatted string representation of the category.
        
        Returns:
            Multi-line string with category header, ledger entries, and total
        """
        lines: list[str] = []
        
        # Header with category name centered and padded with asterisks
        header = f"{self.name:*^{TITLE_WIDTH}}"
        lines.append(header)
        
        # Ledger entries
        for entry in self.ledger:
            # Truncate description if too long
            description = entry.description[:DESCRIPTION_MAX_LENGTH]
            # Format amount with 2 decimal places
            amount_str = f"{entry.amount:.2f}"
            # Format line: description left-aligned, amount right-aligned
            line = f"{description:<{DESCRIPTION_MAX_LENGTH}}{amount_str:>{AMOUNT_FORMAT_WIDTH}}"
            lines.append(line)
        
        # Total line
        total = self.get_balance()
        lines.append(f"Total: {total:.2f}")
        
        return "\n".join(lines)
    
    def __repr__(self) -> str:
        """Return developer-friendly string representation."""
        return f"{self.__class__.__name__}(name={self.name!r}, balance={self.get_balance():.2f})"


def _calculate_spending_percentages(
    categories: list[Category]
) -> list[int]:
    """
    Calculate spending percentages for each category.
    
    Percentages are rounded down to the nearest 10 (e.g., 73% becomes 70%).
    
    Args:
        categories: List of categories to analyze
        
    Returns:
        List of percentages (0-100) for each category
    """
    if not categories:
        return []
    
    # Calculate total withdrawals for each category
    withdrawals = [category.get_total_withdrawals() for category in categories]
    total_withdrawals = sum(withdrawals)
    
    # Handle edge case: no withdrawals
    if total_withdrawals == 0:
        return [0] * len(categories)
    
    # Calculate percentages and round down to nearest 10
    percentages = [
        int((withdrawal / total_withdrawals * 100) // 10 * 10)
        for withdrawal in withdrawals
    ]
    
    return percentages


def _build_chart_bars(percentages: list[int], row: int) -> str:
    """
    Build a single row of the chart bars.
    
    Args:
        percentages: List of percentages for each category
        row: Current row percentage level
        
    Returns:
        String representing the bars for this row
    """
    bars = []
    for percentage in percentages:
        if row <= percentage:
            bars.append(f" {CHART_MARKER} ")
        else:
            bars.append("   ")
    return "".join(bars)


def _build_chart_labels(categories: list[Category]) -> list[str]:
    """
    Build the category name labels for the chart.
    
    Args:
        categories: List of categories
        
    Returns:
        List of padded category names (all same length)
    """
    if not categories:
        return []
    
    max_name_length = max(len(category.name) for category in categories)
    
    # Pad all names to the same length
    padded_names = [
        category.name + " " * (max_name_length - len(category.name))
        for category in categories
    ]
    
    return padded_names


def create_spend_chart(categories: list[Category]) -> str:
    """
    Create a text-based bar chart showing spending percentages by category.
    
    The chart displays spending percentages as vertical bars, with category
    names displayed below the chart.
    
    Args:
        categories: List of Category instances to include in the chart
        
    Returns:
        Multi-line string representing the spending chart
        
    Examples:
        >>> food = Category('Food')
        >>> food.withdraw(10.15, 'groceries')
        >>> clothing = Category('Clothing')
        >>> clothing.withdraw(15.89, 'shopping')
        >>> chart = create_spend_chart([food, clothing])
        >>> 'Percentage spent by category' in chart
        True
    """
    if not categories:
        return CHART_HEADER + "\n"
    
    # Calculate percentages
    percentages = _calculate_spending_percentages(categories)
    
    # Build chart lines
    chart_lines: list[str] = [CHART_HEADER]
    
    # Build percentage rows (100 down to 0, step 10)
    for row in range(CHART_MAX_PERCENTAGE, -1, -CHART_STEP):
        bars = _build_chart_bars(percentages, row)
        chart_lines.append(f"{row:>3}|{bars} ")
    
    # Build separator line
    separator_length = len(categories) * CHART_SPACING + 1
    chart_lines.append(" " * 4 + "-" * separator_length)
    
    # Build category name labels
    padded_names = _build_chart_labels(categories)
    if padded_names:
        max_name_length = len(padded_names[0])
        for i in range(max_name_length):
            label_row = " " * 4
            for name in padded_names:
                label_row += f" {name[i]} "
            chart_lines.append(label_row + " ")
    
    return "\n".join(chart_lines)


def main() -> None:
    """Demonstrate the budget category functionality."""
    print("=" * 60)
    print("Budget Category Examples")
    print("=" * 60)
    
    # Create categories
    food = Category('Food')
    food.deposit(1000, 'deposit')
    food.withdraw(10.15, 'groceries')
    food.withdraw(15.89, 'restaurant and more food for dessert')
    
    clothing = Category('Clothing')
    food.transfer(500, clothing)
    clothing.withdraw(300)
    
    # Display category ledgers
    print("\n" + "=" * 60)
    print("Food Category Ledger:")
    print("=" * 60)
    print(food)
    
    print("\n" + "=" * 60)
    print("Clothing Category Ledger:")
    print("=" * 60)
    print(clothing)
    
    # Display spending chart
    print("\n" + "=" * 60)
    print("Spending Chart:")
    print("=" * 60)
    categories = [food, clothing]
    print(create_spend_chart(categories))


if __name__ == '__main__':
    main()