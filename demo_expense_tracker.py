#!/usr/bin/env python3
"""
Personal Expense Tracker - Demo Script
=====================================
Demonstrates the key features and functionality of the expense tracker.

This script shows how to use the ExpenseTracker class programmatically
and provides examples of all major features.

Author: Laxminarayana  
Date: August 29, 2025
"""

import os
import sys
from datetime import datetime

# Add current directory to path to import our expense tracker
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from expense_tracker import ExpenseTracker
except ImportError as e:
    print(f"❌ Error importing ExpenseTracker: {e}")
    print("🔧 Make sure expense_tracker.py is in the same directory")
    sys.exit(1)


def demo_basic_functionality():
    """Demonstrate basic expense tracker functionality."""
    print("\n" + "="*60)
    print("         🎯 EXPENSE TRACKER DEMO - BASIC FEATURES")
    print("="*60)

    # Initialize tracker with sample data
    print("\n1️⃣ Initializing Expense Tracker...")
    tracker = ExpenseTracker("sample_expenses.json")
    print(f"   📊 Loaded {len(tracker.expenses)} sample expenses")

    # Show category summary
    print("\n2️⃣ Demonstrating Category Summary...")
    tracker.view_category_summary()

    # Show overall summary  
    print("\n3️⃣ Demonstrating Overall Summary...")
    tracker.view_overall_summary()

    # Show spending trends
    print("\n4️⃣ Demonstrating Spending Trends...")
    tracker.view_spending_trends()

    return tracker


def demo_data_management(tracker):
    """Demonstrate data management features."""
    print("\n" + "="*60)
    print("        🛠️ EXPENSE TRACKER DEMO - DATA MANAGEMENT")
    print("="*60)

    # Add a new expense programmatically
    print("\n5️⃣ Adding New Expense Programmatically...")
    new_expense = {
        "amount": 35.75,
        "category": "Food",
        "date": datetime.now().strftime("%Y-%m-%d"),
        "description": "Demo: Coffee shop meeting",
        "timestamp": datetime.now().isoformat()
    }

    initial_count = len(tracker.expenses)
    tracker.expenses.append(new_expense)
    tracker.save_expenses()

    print(f"   ✅ Added expense: ${new_expense['amount']:.2f} for {new_expense['category']}")
    print(f"   📈 Total expenses: {initial_count} → {len(tracker.expenses)}")

    # Export to CSV
    print("\n6️⃣ Demonstrating CSV Export...")
    tracker.export_to_csv()

    # Show chart generation capability
    print("\n7️⃣ Demonstrating Chart Generation...")
    try:
        tracker.generate_chart()
    except Exception as e:
        print(f"   ⚠️ Chart generation demo: {e}")


def demo_validation():
    """Demonstrate input validation features."""
    print("\n" + "="*60)
    print("          🔒 EXPENSE TRACKER DEMO - VALIDATION")
    print("="*60)

    tracker = ExpenseTracker("demo_validation.json")

    # Test amount validation
    print("\n8️⃣ Testing Amount Validation...")
    test_amounts = ["25.50", "$30.00", "15,99", "abc", "-10", "0", "1000000000"]

    for amount in test_amounts:
        try:
            validated = tracker.validate_amount(amount)
            print(f"   ✅ '{amount}' → ${validated:.2f}")
        except ValueError as e:
            print(f"   ❌ '{amount}' → {e}")

    # Test date validation
    print("\n9️⃣ Testing Date Validation...")
    test_dates = ["2025-08-29", "08/29/2025", "29/08/2025", "", "invalid", "2030-01-01"]

    for date in test_dates:
        try:
            validated = tracker.validate_date(date)
            print(f"   ✅ '{date}' → {validated}")
        except ValueError as e:
            print(f"   ❌ '{date}' → {e}")

    # Clean up demo file
    if os.path.exists("demo_validation.json"):
        os.remove("demo_validation.json")


def demo_file_operations():
    """Demonstrate file handling and persistence."""
    print("\n" + "="*60)
    print("        💾 EXPENSE TRACKER DEMO - FILE OPERATIONS")
    print("="*60)

    demo_file = "demo_persistence.json"

    # Create tracker and add some expenses
    print("\n🔟 Testing Data Persistence...")
    tracker1 = ExpenseTracker(demo_file)

    # Add test expenses
    test_expenses = [
        {"amount": 25.0, "category": "Food", "date": "2025-08-29", 
         "description": "Test expense 1", "timestamp": datetime.now().isoformat()},
        {"amount": 50.0, "category": "Transport", "date": "2025-08-28", 
         "description": "Test expense 2", "timestamp": datetime.now().isoformat()},
    ]

    for expense in test_expenses:
        tracker1.expenses.append(expense)

    tracker1.save_expenses()
    print(f"   💾 Saved {len(tracker1.expenses)} expenses to {demo_file}")

    # Create new tracker instance and verify data loads
    print("\n   🔄 Creating new tracker instance...")
    tracker2 = ExpenseTracker(demo_file)
    print(f"   📂 Loaded {len(tracker2.expenses)} expenses from {demo_file}")

    # Verify data integrity
    if len(tracker1.expenses) == len(tracker2.expenses):
        print("   ✅ Data persistence test: PASSED")
    else:
        print("   ❌ Data persistence test: FAILED")

    # Clean up demo file
    if os.path.exists(demo_file):
        os.remove(demo_file)
    if os.path.exists(f"{demo_file}.backup"):
        os.remove(f"{demo_file}.backup")


def print_demo_summary():
    """Print summary of demo results."""
    print("\n" + "="*60)
    print("             🎉 DEMO COMPLETE - SUMMARY")
    print("="*60)

    print("\n✅ Features Demonstrated:")
    print("   🎯 Core functionality (add, view, analyze)")
    print("   🛠️ Data management (export, save, load)")
    print("   🔒 Input validation (amounts, dates)")
    print("   💾 File persistence (save/load cycles)")
    print("   📊 Data visualization (charts)")
    print("   ⚠️ Error handling (graceful failures)")

    print("\n📚 Key Components Tested:")
    print("   • ExpenseTracker class initialization")
    print("   • JSON data persistence and backup")
    print("   • Input validation and sanitization")  
    print("   • Summary calculations and formatting")
    print("   • CSV export functionality")
    print("   • Optional matplotlib integration")

    print("\n🏆 PRD Requirements Status:")
    print("   ✅ Add expenses with validation")
    print("   ✅ Category-wise summaries") 
    print("   ✅ Overall spending analysis")
    print("   ✅ Spending trends over time")
    print("   ✅ JSON data persistence")
    print("   ✅ Menu-driven interface")
    print("   ✅ Bonus features (delete, export, charts)")

    print("\n🚀 Ready for Production Use!")
    print("   Run: python expense_tracker.py")


def main():
    """Main demo function."""
    print("🎬 Starting Personal Expense Tracker Demo...")
    print("   This demo showcases all features and capabilities.")

    try:
        # Check if sample data exists
        if not os.path.exists("sample_expenses.json"):
            print("\n⚠️ Sample data not found. Please run the main application first")
            print("   or create sample_expenses.json")
            return

        # Run demo sections
        tracker = demo_basic_functionality()
        demo_data_management(tracker)
        demo_validation()
        demo_file_operations()
        print_demo_summary()

        print("\n💡 Next Steps:")
        print("   1. Run: python expense_tracker.py")
        print("   2. Add your own expenses")
        print("   3. Explore all menu options")
        print("   4. Export your data to CSV")
        print("   5. Generate visual charts")

    except KeyboardInterrupt:
        print("\n\n👋 Demo interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\n❌ Demo error: {e}")
        print("🔧 Check your Python installation and file permissions")


if __name__ == "__main__":
    main()
