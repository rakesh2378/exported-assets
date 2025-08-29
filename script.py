# Create the main Personal Expense Tracker application
expense_tracker_code = '''#!/usr/bin/env python3
"""
Personal Expense Tracker
========================
A Python-based console application for tracking daily expenses.

Author: Laxminarayana
Date: August 29, 2025
Version: 1.0

Features:
- Add expenses with amount, category, and date validation
- View summaries by category, overall stats, and spending trends
- Data persistence using JSON file storage
- Menu-driven CLI interface with error handling
- Bonus features: Edit/delete expenses, CSV export, data visualization

Requirements:
- Python 3.7+
- Optional: matplotlib for charts
"""

import json
import os
import csv
from datetime import datetime
from collections import Counter, defaultdict


class ExpenseTracker:
    """Main class for the Personal Expense Tracker application."""
    
    def __init__(self, filename="expenses.json"):
        """
        Initialize the expense tracker.
        
        Args:
            filename (str): Name of the JSON file to store expenses
        """
        self.filename = filename
        self.expenses = []
        self.load_expenses()
    
    def load_expenses(self):
        """Load expenses from JSON file if it exists."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r', encoding='utf-8') as file:
                    data = json.load(file)
                    self.expenses = data if isinstance(data, list) else []
                print(f"✓ Loaded {len(self.expenses)} expenses from {self.filename}")
            except (json.JSONDecodeError, FileNotFoundError) as e:
                print(f"⚠ Error loading expenses: {e}")
                print("Starting with empty expense list.")
                self.expenses = []
        else:
            print(f"📁 No existing expense file found. Creating new tracker.")
            self.expenses = []
    
    def save_expenses(self):
        """Save expenses to JSON file with error handling."""
        try:
            # Create backup of existing file
            if os.path.exists(self.filename):
                backup_name = f"{self.filename}.backup"
                os.rename(self.filename, backup_name)
            
            with open(self.filename, 'w', encoding='utf-8') as file:
                json.dump(self.expenses, file, indent=2, ensure_ascii=False)
            
            # Remove backup if save was successful
            backup_name = f"{self.filename}.backup"
            if os.path.exists(backup_name):
                os.remove(backup_name)
                
            print("💾 Expenses saved successfully!")
        except Exception as e:
            print(f"❌ Error saving expenses: {e}")
            # Restore backup if it exists
            backup_name = f"{self.filename}.backup"
            if os.path.exists(backup_name):
                os.rename(backup_name, self.filename)
                print("🔄 Restored from backup.")
    
    def validate_amount(self, amount_str):
        """
        Validate and convert amount to float.
        
        Args:
            amount_str (str): Amount as string input
            
        Returns:
            float: Validated amount
            
        Raises:
            ValueError: If amount is invalid
        """
        try:
            # Remove commas and currency symbols
            cleaned_amount = amount_str.replace(',', '').replace('$', '').strip()
            amount = float(cleaned_amount)
            
            if amount <= 0:
                raise ValueError("Amount must be positive")
            if amount > 1000000:  # Reasonable upper limit
                raise ValueError("Amount seems too large")
                
            return round(amount, 2)  # Round to 2 decimal places
        except ValueError as e:
            if "could not convert" in str(e):
                raise ValueError("Please enter a valid number")
            raise e
    
    def validate_date(self, date_str):
        """
        Validate date format and return standardized date string.
        
        Args:
            date_str (str): Date string input
            
        Returns:
            str: Validated date in YYYY-MM-DD format
            
        Raises:
            ValueError: If date format is invalid
        """
        if not date_str.strip():  # Empty string means today
            return datetime.now().strftime("%Y-%m-%d")
        
        # Try different date formats
        date_formats = ["%Y-%m-%d", "%m/%d/%Y", "%d/%m/%Y", "%Y-%m-%d"]
        
        for fmt in date_formats:
            try:
                parsed_date = datetime.strptime(date_str.strip(), fmt)
                # Check if date is not in the future
                if parsed_date.date() > datetime.now().date():
                    raise ValueError("Date cannot be in the future")
                return parsed_date.strftime("%Y-%m-%d")
            except ValueError:
                continue
        
        raise ValueError("Invalid date format. Use YYYY-MM-DD, MM/DD/YYYY, or DD/MM/YYYY")
    
    def add_expense(self):
        """Add a new expense with user input and validation."""
        print("\\n" + "="*50)
        print("           ADD NEW EXPENSE")
        print("="*50)
        
        try:
            # Get and validate amount
            while True:
                amount_input = input("💰 Enter amount ($): ").strip()
                if not amount_input:
                    print("❌ Amount cannot be empty. Please try again.")
                    continue
                    
                try:
                    amount = self.validate_amount(amount_input)
                    break
                except ValueError as e:
                    print(f"❌ {e}. Please try again.")
            
            # Get category with suggestions
            print("\\n📂 Expense categories (or create your own):")
            common_categories = ["Food", "Transport", "Entertainment", "Shopping", 
                               "Bills", "Healthcare", "Education", "Other"]
            for i, cat in enumerate(common_categories, 1):
                print(f"  {i}. {cat}")
            
            category_input = input("\\n📂 Enter category name or number: ").strip()
            
            # Handle numeric input for predefined categories
            if category_input.isdigit():
                cat_num = int(category_input)
                if 1 <= cat_num <= len(common_categories):
                    category = common_categories[cat_num - 1]
                else:
                    category = "Other"
            else:
                category = category_input.title() if category_input else "Other"
            
            # Get and validate date
            date_input = input("📅 Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
            try:
                expense_date = self.validate_date(date_input)
            except ValueError as e:
                print(f"❌ {e}. Using today's date.")
                expense_date = datetime.now().strftime("%Y-%m-%d")
            
            # Get optional description
            description = input("📝 Enter description (optional): ").strip()
            
            # Create expense record
            expense = {
                "amount": amount,
                "category": category,
                "date": expense_date,
                "description": description,
                "timestamp": datetime.now().isoformat()
            }
            
            # Add to expenses and save
            self.expenses.append(expense)
            self.save_expenses()
            
            # Success message
            print("\\n" + "✓"*50)
            print("         EXPENSE ADDED SUCCESSFULLY!")
            print("✓"*50)
            print(f"💰 Amount: ${amount:.2f}")
            print(f"📂 Category: {category}")
            print(f"📅 Date: {expense_date}")
            if description:
                print(f"📝 Description: {description}")
            print()
            
        except KeyboardInterrupt:
            print("\\n\\n⚠ Operation cancelled by user.")
        except Exception as e:
            print(f"\\n❌ Unexpected error: {e}")
    
    def view_category_summary(self):
        """Display expense summary grouped by category."""
        if not self.expenses:
            print("\\n📊 No expenses recorded yet. Add some expenses first!")
            return
        
        print("\\n" + "="*60)
        print("              CATEGORY-WISE SUMMARY")
        print("="*60)
        
        # Calculate category totals
        category_totals = defaultdict(float)
        category_counts = defaultdict(int)
        
        for expense in self.expenses:
            category_totals[expense['category']] += expense['amount']
            category_counts[expense['category']] += 1
        
        # Sort by amount (descending)
        sorted_categories = sorted(category_totals.items(), key=lambda x: x[1], reverse=True)
        total_amount = sum(category_totals.values())
        
        print(f"{'Category':<15} {'Count':<7} {'Amount':<12} {'Percentage':<10} {'Avg/Item':<10}")
        print("-" * 60)
        
        for category, amount in sorted_categories:
            count = category_counts[category]
            percentage = (amount / total_amount) * 100 if total_amount > 0 else 0
            avg_amount = amount / count if count > 0 else 0
            
            print(f"{category:<15} {count:<7} ${amount:<11.2f} {percentage:<9.1f}% ${avg_amount:<9.2f}")
        
        print("-" * 60)
        print(f"{'TOTAL':<15} {len(self.expenses):<7} ${total_amount:<11.2f} {'100.0%':<10}")
        print()
    
    def view_overall_summary(self):
        """Display overall spending statistics and insights."""
        if not self.expenses:
            print("\\n📊 No expenses recorded yet. Add some expenses first!")
            return
        
        print("\\n" + "="*60)
        print("               OVERALL SUMMARY")
        print("="*60)
        
        # Basic statistics
        total_amount = sum(expense['amount'] for expense in self.expenses)
        total_count = len(self.expenses)
        average_expense = total_amount / total_count
        
        # Date range analysis
        dates = [expense['date'] for expense in self.expenses]
        earliest_date = min(dates)
        latest_date = max(dates)
        date_range = (datetime.strptime(latest_date, "%Y-%m-%d") - 
                     datetime.strptime(earliest_date, "%Y-%m-%d")).days + 1
        
        # Category analysis
        categories = [expense['category'] for expense in self.expenses]
        most_common = Counter(categories).most_common(3)
        
        # Amount analysis
        amounts = [expense['amount'] for expense in self.expenses]
        highest_expense = max(amounts)
        lowest_expense = min(amounts)
        
        print(f"📈 Total Expenses: {total_count:,}")
        print(f"💰 Total Amount: ${total_amount:,.2f}")
        print(f"📊 Average Expense: ${average_expense:.2f}")
        print(f"📅 Period: {earliest_date} to {latest_date} ({date_range} days)")
        print(f"📈 Daily Average: ${total_amount/date_range:.2f}")
        print()
        print(f"🔺 Highest Expense: ${highest_expense:.2f}")
        print(f"🔻 Lowest Expense: ${lowest_expense:.2f}")
        print()
        print("🏆 Top Categories:")
        for i, (category, count) in enumerate(most_common, 1):
            percentage = (count / total_count) * 100
            print(f"  {i}. {category}: {count} expenses ({percentage:.1f}%)")
        
        # Recent activity
        print("\\n📅 Recent Expenses (Last 5):")
        recent_expenses = sorted(self.expenses, key=lambda x: x['timestamp'], reverse=True)[:5]
        for expense in recent_expenses:
            desc_text = f" - {expense['description']}" if expense['description'] else ""
            print(f"  ${expense['amount']:>8.2f} | {expense['category']:<12} | {expense['date']}{desc_text}")
        print()
    
    def view_spending_trends(self):
        """Display spending trends over time (daily and monthly)."""
        if not self.expenses:
            print("\\n📊 No expenses recorded yet. Add some expenses first!")
            return
        
        print("\\n" + "="*60)
        print("               SPENDING TRENDS")
        print("="*60)
        
        # Monthly trends
        monthly_totals = defaultdict(float)
        monthly_counts = defaultdict(int)
        
        for expense in self.expenses:
            month_key = expense['date'][:7]  # YYYY-MM
            monthly_totals[month_key] += expense['amount']
            monthly_counts[month_key] += 1
        
        print("📅 Monthly Spending:")
        print(f"{'Month':<10} {'Expenses':<10} {'Amount':<12} {'Daily Avg':<10}")
        print("-" * 42)
        
        for month in sorted(monthly_totals.keys()):
            amount = monthly_totals[month]
            count = monthly_counts[month]
            # Calculate days in month for this data
            month_expenses = [e for e in self.expenses if e['date'].startswith(month)]
            unique_days = len(set(e['date'] for e in month_expenses))
            daily_avg = amount / unique_days if unique_days > 0 else 0
            
            print(f"{month:<10} {count:<10} ${amount:<11.2f} ${daily_avg:<9.2f}")
        
        # Weekly trends (last 4 weeks)
        print("\\n📈 Recent Daily Spending (Last 10 days with expenses):")
        daily_totals = defaultdict(float)
        for expense in self.expenses:
            daily_totals[expense['date']] += expense['amount']
        
        sorted_days = sorted(daily_totals.items(), key=lambda x: x[0], reverse=True)[:10]
        
        for date, amount in sorted_days:
            day_expenses = [e for e in self.expenses if e['date'] == date]
            count = len(day_expenses)
            weekday = datetime.strptime(date, "%Y-%m-%d").strftime("%A")
            print(f"  {date} ({weekday}): ${amount:>8.2f} ({count} expenses)")
        print()
    
    def export_to_csv(self):
        """Export all expenses to a CSV file."""
        if not self.expenses:
            print("\\n📊 No expenses to export!")
            return
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        csv_filename = f"expenses_export_{timestamp}.csv"
        
        try:
            with open(csv_filename, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = ['date', 'amount', 'category', 'description', 'timestamp']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                writer.writeheader()
                for expense in self.expenses:
                    writer.writerow(expense)
            
            print(f"\\n✅ SUCCESS!")
            print(f"📁 Exported {len(self.expenses)} expenses to: {csv_filename}")
            print(f"📊 File size: {os.path.getsize(csv_filename):,} bytes")
        except Exception as e:
            print(f"\\n❌ Error exporting to CSV: {e}")
    
    def delete_expense(self):
        """Allow user to delete specific expenses."""
        if not self.expenses:
            print("\\n📊 No expenses to delete!")
            return
        
        print("\\n" + "="*60)
        print("                DELETE EXPENSE")
        print("="*60)
        
        # Show recent expenses
        recent_expenses = sorted(self.expenses, key=lambda x: x['timestamp'], reverse=True)[:15]
        
        print(f"{'#':<3} {'Date':<12} {'Amount':<10} {'Category':<12} {'Description':<20}")
        print("-" * 60)
        
        for i, expense in enumerate(recent_expenses, 1):
            desc = expense['description'][:17] + "..." if len(expense['description']) > 20 else expense['description']
            print(f"{i:<3} {expense['date']:<12} ${expense['amount']:<9.2f} {expense['category']:<12} {desc:<20}")
        
        try:
            choice = input(f"\\nEnter expense number to delete (1-{len(recent_expenses)}) or 'cancel': ").strip()
            
            if choice.lower() == 'cancel':
                print("❌ Delete operation cancelled.")
                return
            
            index = int(choice) - 1
            if 0 <= index < len(recent_expenses):
                expense_to_delete = recent_expenses[index]
                
                # Confirm deletion
                print(f"\\n⚠️  CONFIRM DELETION:")
                print(f"📅 Date: {expense_to_delete['date']}")
                print(f"💰 Amount: ${expense_to_delete['amount']:.2f}")
                print(f"📂 Category: {expense_to_delete['category']}")
                if expense_to_delete['description']:
                    print(f"📝 Description: {expense_to_delete['description']}")
                
                confirm = input("\\nType 'DELETE' to confirm: ").strip()
                if confirm == 'DELETE':
                    # Remove from expenses list using timestamp as unique identifier
                    self.expenses = [e for e in self.expenses if e['timestamp'] != expense_to_delete['timestamp']]
                    self.save_expenses()
                    print("\\n✅ Expense deleted successfully!")
                else:
                    print("❌ Deletion cancelled.")
            else:
                print("❌ Invalid selection.")
        
        except (ValueError, IndexError):
            print("❌ Invalid input. Please enter a valid number.")
        except Exception as e:
            print(f"❌ Error deleting expense: {e}")
    
    def generate_chart(self):
        """Generate pie chart visualization of expenses by category."""
        if not self.expenses:
            print("\\n📊 No expenses to visualize!")
            return
        
        try:
            import matplotlib.pyplot as plt
            
            # Calculate category totals
            category_totals = defaultdict(float)
            for expense in self.expenses:
                category_totals[expense['category']] += expense['amount']
            
            categories = list(category_totals.keys())
            amounts = list(category_totals.values())
            
            # Create pie chart
            plt.figure(figsize=(12, 8))
            colors = plt.cm.Set3(range(len(categories)))
            
            wedges, texts, autotexts = plt.pie(amounts, labels=categories, autopct='%1.1f%%', 
                                               startangle=90, colors=colors)
            
            # Enhance appearance
            plt.title('Expense Distribution by Category', fontsize=16, fontweight='bold', pad=20)
            
            # Make percentage text more readable
            for autotext in autotexts:
                autotext.set_color('white')
                autotext.set_fontweight('bold')
            
            plt.axis('equal')
            
            # Save chart
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            chart_filename = f"expense_chart_{timestamp}.png"
            plt.savefig(chart_filename, dpi=300, bbox_inches='tight', 
                       facecolor='white', edgecolor='none')
            
            print(f"\\n📊 Chart generated successfully!")
            print(f"📁 Saved as: {chart_filename}")
            
            # Try to show the chart (may not work in all environments)
            try:
                plt.show()
            except:
                print("💡 Chart file saved. Open it with an image viewer to see the visualization.")
            
        except ImportError:
            print("\\n⚠️  Matplotlib not installed.")
            print("💡 To enable charts, install matplotlib:")
            print("   pip install matplotlib")
        except Exception as e:
            print(f"\\n❌ Error generating chart: {e}")
    
    def display_menu(self):
        """Display the main application menu."""
        print("\\n" + "="*60)
        print("            🏦 PERSONAL EXPENSE TRACKER 🏦")
        print("="*60)
        print("1. 💰 Add Expense")
        print("2. 📂 View Summary by Category")
        print("3. 📊 View Overall Summary")
        print("4. 📈 View Spending Trends")
        print("5. 📤 Export to CSV")
        print("6. 🗑️  Delete Expense")
        print("7. 📊 Generate Chart")
        print("8. 🚪 Exit")
        print("-" * 60)
        print(f"💾 Data file: {self.filename} | 📝 Total expenses: {len(self.expenses)}")
        print("-" * 60)
    
    def run(self):
        """Main application loop with menu handling."""
        print("\\n🎉 Welcome to Personal Expense Tracker!")
        print(f"📁 Data will be saved to: {os.path.abspath(self.filename)}")
        
        while True:
            try:
                self.display_menu()
                choice = input("\\n👉 Select an option (1-8): ").strip()
                
                if choice == '1':
                    self.add_expense()
                elif choice == '2':
                    self.view_category_summary()
                elif choice == '3':
                    self.view_overall_summary()
                elif choice == '4':
                    self.view_spending_trends()
                elif choice == '5':
                    self.export_to_csv()
                elif choice == '6':
                    self.delete_expense()
                elif choice == '7':
                    self.generate_chart()
                elif choice == '8':
                    print("\\n" + "="*50)
                    print("      Thank you for using Expense Tracker! 🙏")
                    print("         Your data has been saved safely.")
                    print("="*50)
                    break
                else:
                    print("\\n❌ Invalid choice. Please select options 1-8.")
                
                # Wait for user to continue
                if choice in ['2', '3', '4']:
                    input("\\n🔍 Press Enter to continue...")
                
            except KeyboardInterrupt:
                print("\\n\\n👋 Goodbye! Your data has been saved.")
                break
            except Exception as e:
                print(f"\\n❌ Unexpected error: {e}")
                print("🔄 Returning to main menu...")
                input("Press Enter to continue...")


def main():
    """Entry point for the Personal Expense Tracker application."""
    try:
        # Initialize and run the expense tracker
        tracker = ExpenseTracker()
        tracker.run()
    except Exception as e:
        print(f"💥 Failed to start expense tracker: {e}")
        print("🔧 Please check your Python installation and try again.")


if __name__ == "__main__":
    main()
'''

# Save the main application file
with open('expense_tracker.py', 'w', encoding='utf-8') as f:
    f.write(expense_tracker_code)

print("✅ Created main application: expense_tracker.py")
print(f"📁 File size: {len(expense_tracker_code):,} characters")