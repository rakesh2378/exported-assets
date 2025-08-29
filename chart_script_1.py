import plotly.express as px
import pandas as pd

# Create the data  
data = [
    {"month": "2025-07", "month_name": "July 2025", "amount": 4509.35, "days": 31},
    {"month": "2025-08", "month_name": "August 2025", "amount": 6509.36, "days": 28}
]

df = pd.DataFrame(data)

# Convert amounts to thousands for display
df['amount_k'] = df['amount'] / 1000

# Create bar chart
fig = px.bar(df, 
             x='month_name', 
             y='amount_k',
             title='Monthly Spending Trends',
             color_discrete_sequence=['#1FB8CD'])

# Update traces
fig.update_traces(cliponaxis=False)

# Update layout for axis labels (keeping under 15 characters)  
fig.update_xaxes(title='Month')
fig.update_yaxes(title='Amount ($k)')

# Format y-axis to show values with proper decimal places
fig.update_yaxes(tickformat='.2f')

# Save the chart
fig.write_image('monthly_spending_chart.png')