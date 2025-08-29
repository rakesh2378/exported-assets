import plotly.express as px
import pandas as pd

# Create the data
data = [
  {"category": "Education", "amount": 3616.17, "percentage": 32.8},
  {"category": "Shopping", "amount": 2967.48, "percentage": 26.9}, 
  {"category": "Bills", "amount": 2365.40, "percentage": 21.5},
  {"category": "Entertainment", "amount": 681.49, "percentage": 6.2},
  {"category": "Food", "amount": 608.20, "percentage": 5.5},
  {"category": "Healthcare", "amount": 516.76, "percentage": 4.7},
  {"category": "Transport", "amount": 263.21, "percentage": 2.4}
]

df = pd.DataFrame(data)

# Create colors list using brand colors
colors = ['#1FB8CD', '#DB4545', '#2E8B57', '#5D878F', '#D2BA4C', '#B4413C', '#964325']

# Create the pie chart
fig = px.pie(df, 
             values='amount', 
             names='category',
             title='Expense Distribution by Category')

# Update colors
fig.update_traces(marker=dict(colors=colors))

# Add custom text with percentages and abbreviated amounts
def format_amount(amount):
    if amount >= 1000:
        return f"${amount/1000:.1f}k"
    else:
        return f"${amount:.0f}"

# Create custom text for each slice
custom_text = []
for _, row in df.iterrows():
    formatted_amount = format_amount(row['amount'])
    custom_text.append(f"{row['category']}<br>{row['percentage']}%<br>{formatted_amount}")

fig.update_traces(
    text=custom_text,
    textinfo='text'
)

# Update layout for uniform text size and hide overflow
fig.update_layout(uniformtext_minsize=14, uniformtext_mode='hide')

# Save the chart
fig.write_image('expense_distribution.png')