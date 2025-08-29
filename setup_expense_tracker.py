#!/usr/bin/env python3
"""
Personal Expense Tracker - Project Setup Script  
===============================================
Quick setup script to verify the environment and prepare the application.

Author: Laxminarayana
Date: August 29, 2025
"""

import os
import sys
import subprocess

def check_python_version():
    """Check if Python version meets requirements."""
    print("🐍 Checking Python version...")
    version = sys.version_info

    if version.major >= 3 and version.minor >= 7:
        print(f"   ✅ Python {version.major}.{version.minor}.{version.micro} (supported)")
        return True
    else:
        print(f"   ❌ Python {version.major}.{version.minor}.{version.micro} (requires 3.7+)")
        return False

def check_project_files():
    """Check if all required project files exist."""
    print("\n📁 Checking project files...")

    required_files = [
        'expense_tracker.py',
        'sample_expenses.json', 
        'README.md',
        'requirements.txt'
    ]

    missing_files = []
    for file in required_files:
        if os.path.exists(file):
            print(f"   ✅ {file}")
        else:
            print(f"   ❌ {file} (missing)")
            missing_files.append(file)

    return len(missing_files) == 0

def install_dependencies():
    """Install optional dependencies."""
    print("\n📦 Installing optional dependencies...")

    try:
        # Try to install matplotlib
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'matplotlib'], 
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print("   ✅ matplotlib installed (charts enabled)")
        return True
    except subprocess.CalledProcessError:
        print("   ⚠️ matplotlib installation failed (charts will be disabled)")
        return False

def run_quick_test():
    """Run a quick functionality test."""
    print("\n🧪 Running quick functionality test...")

    try:
        from expense_tracker import ExpenseTracker

        # Test basic initialization
        tracker = ExpenseTracker("setup_test.json")
        print("   ✅ ExpenseTracker initialization")

        # Test validation functions
        tracker.validate_amount("25.50")
        print("   ✅ Amount validation")

        tracker.validate_date("2025-08-29")
        print("   ✅ Date validation")

        # Clean up test file
        if os.path.exists("setup_test.json"):
            os.remove("setup_test.json")

        print("   ✅ Quick test passed")
        return True

    except Exception as e:
        print(f"   ❌ Quick test failed: {e}")
        return False

def display_usage_instructions():
    """Display usage instructions."""
    print("\n" + "="*50)
    print("        🚀 SETUP COMPLETE - USAGE GUIDE")
    print("="*50)

    print("\n📖 Available Commands:")
    print("   🏦 python expense_tracker.py      # Start the main application")
    print("   🎬 python demo_expense_tracker.py # See feature demonstration")
    print("   🧪 python test_expense_tracker.py # Run comprehensive tests")

    print("\n💡 Quick Start:")
    print("   1. Run: python expense_tracker.py")
    print("   2. Choose option 1 to add your first expense")
    print("   3. Explore options 2-4 to view summaries")
    print("   4. Use options 5-7 for advanced features")

    print("\n📚 Documentation:")
    print("   • README.md - Complete usage guide")
    print("   • Code comments - Implementation details")
    print("   • Sample data - sample_expenses.json for testing")

def main():
    """Main setup function."""
    print("🎯 Personal Expense Tracker - Project Setup")
    print("   Preparing your environment for optimal usage...")

    success = True

    # Check Python version
    if not check_python_version():
        success = False
        print("\n🔧 Please upgrade to Python 3.7 or higher")

    # Check project files
    if not check_project_files():
        success = False
        print("\n🔧 Please ensure all project files are present")

    if success:
        # Install dependencies (optional)
        install_dependencies()

        # Run quick test
        if run_quick_test():
            display_usage_instructions()
            print("\n🎉 Setup completed successfully!")
            print("   Your Personal Expense Tracker is ready to use!")
        else:
            print("\n⚠️ Setup completed with warnings.")
            print("   The application may still work, but consider running tests.")
    else:
        print("\n❌ Setup failed. Please fix the issues above.")

if __name__ == "__main__":
    main()
