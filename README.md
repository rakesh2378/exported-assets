# 🏦 Personal Expense Tracker

A comprehensive Python-based console application for tracking and analyzing personal expenses. Built with robust data validation, persistence, and visualization capabilities.

## 📋 Project Overview

**Project Name:** Personal Expense Tracker  
**Author:** Laxminarayana  
**Date:** August 29, 2025  
**Version:** 1.0.0  

This application enables users to log daily expenses, categorize them, and track spending patterns over time. It emphasizes Python fundamentals while providing real-world financial management utility.

## ✨ Features

### 🎯 Core Features (PRD Requirements)
- ✅ **Add Expenses**: Record expenses with amount, category, and date validation
- ✅ **Category Summaries**: View spending breakdown by expense categories  
- ✅ **Overall Statistics**: Comprehensive spending analysis and insights
- ✅ **Spending Trends**: Daily and monthly spending pattern analysis
- ✅ **Data Persistence**: Automatic JSON file storage with backup functionality
- ✅ **Menu Interface**: Intuitive numbered menu system with error handling

### 🚀 Bonus Features  
- ✅ **Delete Expenses**: Remove incorrect or unwanted expense entries
- ✅ **CSV Export**: Export data for external analysis and record keeping
- ✅ **Data Visualization**: Generate pie charts with matplotlib integration
- ✅ **Advanced Validation**: Multi-format date parsing and amount validation
- ✅ **Error Recovery**: Backup system and graceful error handling
- ✅ **Rich Output**: Colorful console output with emojis and formatting

## 🛠️ Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup Steps

1. **Clone or Download the Project**
   ```bash
   git clone <repository-url>
   cd personal-expense-tracker
   ```

2. **Install Dependencies (Optional)**
   ```bash
   pip install -r requirements.txt
   ```

   The application works without external dependencies. Matplotlib is optional for chart generation.

3. **Run the Application**
   ```bash
   python expense_tracker.py
   ```

## 🚀 Quick Start

### First Time Setup
1. Run the application: `python expense_tracker.py`
2. Choose option 1 to add your first expense
3. Enter amount, category, date, and description
4. View your data with options 2-4
5. Export or visualize with options 5-7

### Sample Data
To test with sample data:
```bash
# Copy sample data as your main data file
cp sample_expenses.json expenses.json
python expense_tracker.py
```

## 📖 Usage Guide

### 💰 Adding Expenses
- Choose option 1 from main menu
- Enter amount (supports $25.50, 25.5, or 25,50 formats)
- Select category from predefined list or create custom
- Enter date (YYYY-MM-DD, MM/DD/YYYY, or leave blank for today)
- Add optional description

### 📊 Viewing Summaries

**Category Summary (Option 2):**
- Shows spending per category with percentages
- Includes expense counts and averages
- Sorted by total amount

**Overall Summary (Option 3):**
- Total and average expenses
- Date range and daily averages
- Top categories and recent activity
- Highest/lowest expense amounts

**Spending Trends (Option 4):**
- Monthly spending breakdown
- Recent daily activity
- Expense frequency analysis

### 🔧 Data Management

**Export to CSV (Option 5):**
- Exports all expenses with timestamp
- Compatible with Excel and other tools
- Includes all expense fields

**Delete Expenses (Option 6):**
- Shows recent expenses with selection
- Requires confirmation for safety
- Maintains data integrity

**Generate Charts (Option 7):**
- Creates pie chart visualization
- Requires matplotlib installation
- Saves chart as PNG file

## 📁 File Structure

```
personal-expense-tracker/
├── expense_tracker.py          # Main application code
├── expenses.json              # Your expense data (auto-created)
├── sample_expenses.json       # Sample data for testing
├── requirements.txt           # Python dependencies
├── README.md                 # This documentation
├── demo_expense_tracker.py   # Demonstration script
└── exports/                  # Generated CSV and chart files
    ├── expenses_export_YYYYMMDD_HHMMSS.csv
    └── expense_chart_YYYYMMDD_HHMMSS.png
```

## 🗄️ Data Format

Expenses are stored as JSON objects with the following structure:

```json
{
  "amount": 25.50,
  "category": "Food",
  "date": "2025-08-29",
  "description": "Lunch at downtown restaurant",
  "timestamp": "2025-08-29T12:30:45.123456"
}
```

### Field Descriptions:
- **amount**: Expense amount as float (required)
- **category**: Expense category as string (required) 
- **date**: Expense date in YYYY-MM-DD format (required)
- **description**: Optional expense description (optional)
- **timestamp**: Creation timestamp in ISO format (auto-generated)

## ⚙️ Configuration

### Default Categories
The application includes these predefined categories:
- 🍕 Food
- 🚗 Transport  
- 🎬 Entertainment
- 🛍️ Shopping
- 📄 Bills
- 🏥 Healthcare
- 📚 Education
- 📦 Other

Users can create custom categories by typing a new name.

### File Locations
- **Main data**: `expenses.json` (in application directory)
- **Backup**: `expenses.json.backup` (created during saves)
- **Exports**: `expenses_export_YYYYMMDD_HHMMSS.csv`
- **Charts**: `expense_chart_YYYYMMDD_HHMMSS.png`

## 🔍 Testing

### Manual Testing
1. **Add Expense Test**: Try various amount and date formats
2. **Validation Test**: Enter invalid amounts, dates, and menu choices
3. **Persistence Test**: Add expenses, restart application, verify data
4. **Export Test**: Generate CSV and verify contents
5. **Delete Test**: Remove expenses and verify removal

### Sample Data Testing
```bash
# Use the provided sample data
cp sample_expenses.json expenses.json
python expense_tracker.py

# Test all menu options with existing data
```

## 🛡️ Error Handling

The application handles various error scenarios:

- **Invalid amounts**: Non-numeric, negative, or excessively large values
- **Invalid dates**: Wrong formats, future dates, impossible dates
- **File errors**: Permission issues, disk space, corrupted files
- **User interrupts**: Ctrl+C handling with graceful exit
- **Missing dependencies**: Optional matplotlib with fallback message

## 🔒 Security & Privacy

- **Local storage only**: No cloud or external server communication
- **File permissions**: Recommends restrictive file access (600)
- **Data validation**: Input sanitization prevents injection attacks  
- **Backup system**: Automatic backups prevent data loss
- **No personal data**: Only expense information is stored

## 📈 Performance

The application is designed to handle:
- **1,000+ expenses** smoothly (as per PRD requirements)
- **Fast startup** with efficient JSON parsing
- **Quick summaries** using optimized data structures
- **Minimal memory usage** with efficient algorithms

## 🐛 Troubleshooting

### Common Issues

**"No module named 'matplotlib'"**
- Charts are optional. Install with: `pip install matplotlib`
- Application works without charts

**"Permission denied" when saving**
- Check file permissions in application directory
- Ensure write access to current folder

**"Invalid JSON" error on startup**
- Backup file may be corrupted
- Delete or rename `expenses.json` to start fresh
- Restore from `expenses.json.backup` if available

**Menu not displaying properly**
- Ensure terminal supports Unicode/emoji characters
- Try running in different terminal application

## 🚀 Future Enhancements

Potential improvements for future versions:
- 📱 Web-based interface
- 📊 Advanced analytics and budgeting
- 🔄 Data synchronization across devices  
- 📧 Budget alerts and notifications
- 💳 Bank statement import
- 📱 Mobile application

## 📄 License

This project is created for educational purposes. Feel free to use, modify, and distribute as needed.

## 🙏 Acknowledgments

- **Python Software Foundation** for the excellent Python language
- **Matplotlib community** for visualization capabilities
- **JSON format** for simple and reliable data storage

## 📞 Support

For issues, questions, or contributions:
1. Check this README for common solutions
2. Review the code comments for implementation details
3. Test with sample data to isolate issues
4. Check Python version compatibility (3.7+)

---

**Created with ❤️ by Laxminarayana | August 29, 2025**

*Happy expense tracking! 💰📊*
