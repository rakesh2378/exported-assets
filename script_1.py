# Create sample expense data for testing and demonstration
import json
from datetime import datetime, timedelta
import random

# Generate realistic sample expense data
sample_expenses = []

# Define expense categories with realistic amounts and descriptions
expense_data = {
    "Food": {
        "descriptions": ["Grocery shopping", "Restaurant dinner", "Coffee shop", "Lunch takeout", 
                        "Fast food", "Snacks", "Breakfast", "Food delivery"],
        "amount_range": (5.0, 120.0)
    },
    "Transport": {
        "descriptions": ["Gas for car", "Bus fare", "Uber ride", "Taxi", "Parking fee", 
                        "Car maintenance", "Train ticket", "Metro card"],
        "amount_range": (3.0, 80.0)
    },
    "Entertainment": {
        "descriptions": ["Movie tickets", "Concert", "Streaming service", "Gaming", 
                        "Books", "Music", "Sports event", "Theater show"],
        "amount_range": (10.0, 150.0)
    },
    "Shopping": {
        "descriptions": ["Clothes", "Electronics", "Home items", "Gifts", "Online purchase", 
                        "Shoes", "Accessories", "Gadgets"],
        "amount_range": (15.0, 300.0)
    },
    "Bills": {
        "descriptions": ["Electricity bill", "Internet bill", "Phone bill", "Water bill", 
                        "Insurance premium", "Rent", "Credit card payment", "Utilities"],
        "amount_range": (25.0, 500.0)
    },
    "Healthcare": {
        "descriptions": ["Doctor visit", "Pharmacy", "Dental checkup", "Gym membership", 
                        "Supplements", "Medical tests", "Eye checkup", "Medicine"],
        "amount_range": (20.0, 250.0)
    },
    "Education": {
        "descriptions": ["Course fee", "Books", "Online class", "Workshop", "Training", 
                        "Certification", "Tuition", "Educational materials"],
        "amount_range": (30.0, 400.0)
    }
}

# Generate expenses for the last 60 days
base_date = datetime.now()
categories = list(expense_data.keys())

for i in range(75):  # Generate 75 sample expenses
    # Random date within last 60 days
    days_ago = random.randint(0, 60)
    expense_date = (base_date - timedelta(days=days_ago)).strftime("%Y-%m-%d")
    
    # Choose category and get appropriate description/amount
    category = random.choice(categories)
    description = random.choice(expense_data[category]["descriptions"])
    
    # Generate amount within realistic range for category
    min_amount, max_amount = expense_data[category]["amount_range"]
    amount = round(random.uniform(min_amount, max_amount), 2)
    
    # Create expense record
    expense = {
        "amount": amount,
        "category": category,
        "date": expense_date,
        "description": description,
        "timestamp": (base_date - timedelta(days=days_ago, 
                                          hours=random.randint(8, 22), 
                                          minutes=random.randint(0, 59))).isoformat()
    }
    
    sample_expenses.append(expense)

# Sort by date for better organization
sample_expenses.sort(key=lambda x: x['date'])

# Save sample data to JSON file
with open('sample_expenses.json', 'w', encoding='utf-8') as f:
    json.dump(sample_expenses, f, indent=2, ensure_ascii=False)

print(f"✅ Generated {len(sample_expenses)} sample expenses")
print("📁 Saved to: sample_expenses.json")

# Display sample statistics
from collections import defaultdict, Counter

total_amount = sum(expense['amount'] for expense in sample_expenses)
category_totals = defaultdict(float)
for expense in sample_expenses:
    category_totals[expense['category']] += expense['amount']

print(f"\n📊 Sample Data Statistics:")
print(f"💰 Total Amount: ${total_amount:,.2f}")
print(f"📈 Average Expense: ${total_amount/len(sample_expenses):.2f}")

print(f"\n📂 Category Breakdown:")
for category in sorted(category_totals.keys()):
    amount = category_totals[category]
    percentage = (amount / total_amount) * 100
    print(f"  {category:<12}: ${amount:>8.2f} ({percentage:>5.1f}%)")

# Date range
dates = [expense['date'] for expense in sample_expenses]
print(f"\n📅 Date Range: {min(dates)} to {max(dates)}")

print(f"📁 File size: {len(json.dumps(sample_expenses, indent=2)):,} characters")